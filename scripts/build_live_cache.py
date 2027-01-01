#!/usr/bin/env python3
"""
심화꼬북 정적 후보 캐시(data/live_cache.json) 생성기 — Supabase Egress 절감용.

배경
  · index.html 의 Live.fetchAll() 이 방문할 때마다 Supabase videos 의 pass 행 전체
    (3,000여 행, 응답 gzip 약 1.7MB · 원본 약 4MB)를 내려받아 Supabase Egress 5.5GB
    한도를 넘겼다(2026-12-21).
  · 후보(🎯 오늘의 후보)·새 채널(🌱 새 채널) 탭이 쓰는 값은 전부
    "pass 행 → 조건 통과(E1) → 채널당 1편·점수(scoreOf) → 상위 30% = items1 /
    가입 90일 이내 = items2 / 최근 7일 소재 지도 = pool" 계산으로 나온다.
    이 계산을 여기서 미리 해 두고, 브라우저는 GitHub Pages 의 정적 JSON 한 파일만 읽는다.
    (같은 계산을 index.html 의 build() 가 폴백용으로 그대로 갖고 있다.)

  · 실행 주체: GitHub Actions crawl-24h.yml (2시간마다) 과 보고 배포 직후.
  · 접속 키: 환경변수 SUPABASE_URL · SUPABASE_SECRET_KEY (깃허브 액션 시크릿) 우선,
    없으면 저장소 밖 config/supabase.json.

  · 2027-01-02 Egress 추가 절감: 응답은 gzip으로 받고(Accept-Encoding: gzip),
    --incremental 는 지난 실행의 원본 행(data/.live_cache_src.json, 로컬 상태)을 재사용해
    pass 영상 목록(vid만)과 바뀐 행만 내려받는다. 새 pass 영상·삭제·수정은 목록 차이와
    updated_at 으로 잡고, 하루(24시간)마다 한 번은 전체를 다시 받아 어긋남을 보정한다.
    (상태 파일은 .gitignore 대상 로컬 파일이라 저장소에 올라가지 않는다.)

사용
  python3 scripts/build_live_cache.py               # data/live_cache.json 갱신(전체 조회)
  python3 scripts/build_live_cache.py --incremental # 바뀐 행만 받아 갱신(첫 실행은 전체)
  python3 scripts/build_live_cache.py --check       # 쓰지 않고 요약만 stdout
"""
import argparse
import datetime
import html
import json
import math
import os
import re
import sys
import urllib.parse
import urllib.request

try:
    from db_heartbeat import beat
except Exception:  # pragma: no cover
    def beat(*args, **kwargs):
        return False

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_FILE = os.path.abspath(os.path.join(REPO_ROOT, "..", "..", "config", "supabase.json"))
OUT_FILE = os.path.join(REPO_ROOT, "data", "live_cache.json")
KST = datetime.timezone(datetime.timedelta(hours=9))

# index.html 의 Live.fetchAll() SEL 과 같은 컬럼(별칭 포함)
SEL = (
    "vid,cat,mult,title,form,track,channel_id,"
    "pub:card_json->api->snippet->>publishedAt,"
    "chid:card_json->api->snippet->>channelId,"
    "chn:card_json->api->snippet->>channelTitle,"
    "vc:card_json->api->statistics->>viewCount,"
    "dur:card_json->api->contentDetails->>duration,"
    "cj:card_json->channel->snippet->>publishedAt,"
    "sc:card_json->channel->statistics->>subscriberCount,"
    "cv:card_json->channel->statistics->>videoCount,"
    "chtot:card_json->channel->statistics->>viewCount,"
    "cc:card_json->analysis->>cat_content,"
    "vm:card_json->analysis->>views_mult,"
    "cm:card_json->>mult,"
    "sh:card_json->analysis->>ch_view_share,"
    "aa:card_json->>analyzed_at,"
    "why:card_json->analysis->why"
)
WHY_KEEP = ("reason", "hook", "form", "title_pattern", "comments")
PAGE = 1000
# 증분 모드 로컬 상태(저장소에 올리지 않는다 — .gitignore 의 data/.live_cache_src.json)
STATE_FILE = os.path.join(REPO_ROOT, "data", ".live_cache_src.json")
STATE_VERSION = 1
FULL_REFRESH_HOURS = 24


# ---- JS(index.html) 와 같은 규칙의 유틸 -------------------------------------
_NAIVE_TS = re.compile(r"^\d{4}-\d\d-\d\dT\d\d:\d\d(:\d\d(\.\d+)?)?$")
_TAG = re.compile(r"</?(br|b|i|u|p|span|div|a|strong|em)(?![A-Za-z])[^>]*>", re.I)
_WS = re.compile(r"\s+")


def clean(s):
    s = "" if s is None else str(s)
    s = html.unescape(s)
    s = _TAG.sub(" ", s)
    return _WS.sub(" ", s).strip()


def num(x):
    if x is None or x == "":
        return float("nan")
    try:
        return float(x)
    except (TypeError, ValueError):
        return float("nan")


def is_finite(x):
    return isinstance(x, (int, float)) and math.isfinite(x)


def ts(s):
    if not s:
        return float("nan")
    s = str(s)
    if _NAIVE_TS.match(s):
        s += "+09:00"
    try:
        if s.endswith("Z"):
            s = s[:-1] + "+00:00"
        dt = datetime.datetime.fromisoformat(s)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=datetime.timezone.utc)
        return dt.timestamp() * 1000.0
    except Exception:
        return float("nan")


def day_of(t):
    d = datetime.datetime.fromtimestamp((t + 9 * 36e5) / 1000.0, datetime.timezone.utc)
    return d.strftime("%Y-%m-%d")


def secs(s):
    m = re.search(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", s or "")
    if not m:
        return float("nan")
    return int(m.group(1) or 0) * 3600 + int(m.group(2) or 0) * 60 + int(m.group(3) or 0)


# ---- Supabase 에서 pass 행 받기 --------------------------------------------
def load_credentials():
    url = os.environ.get("SUPABASE_URL", "").rstrip("/")
    key = os.environ.get("SUPABASE_SECRET_KEY", "")
    if url and key:
        return url, key
    cfg = json.load(open(CONFIG_FILE, encoding="utf-8"))
    return cfg["url"].rstrip("/"), (cfg.get("secret_key") or cfg.get("service_key") or "")


def _headers(key, extra=None):
    h = {
        "apikey": key,
        "Authorization": "Bearer " + key,
        "Accept-Encoding": "gzip",
        "Accept": "application/json",
    }
    if extra:
        h.update(extra)
    return h


def _read_json(req):
    with urllib.request.urlopen(req, timeout=60) as res:
        raw = res.read()
        if "gzip" in (res.headers.get("Content-Encoding") or "").lower():
            import gzip
            raw = gzip.decompress(raw)
    return json.loads(raw.decode("utf-8"))


def _select_rows(url, key, query, select=SEL, paginated=True):
    """videos 에서 select 결과를 Range 페이지로 받는다 (gzip)."""
    rows = []
    start = 0
    while True:
        path = f"{url}/rest/v1/videos?select={select}&{query}&order=vid.asc"
        extra = {"Range": f"{start}-{start + PAGE - 1}", "Range-Unit": "items"} if paginated else None
        page = _read_json(urllib.request.Request(path, headers=_headers(key, extra)))
        rows += page
        if not paginated or len(page) < PAGE:
            break
        start += PAGE
    return rows


def fetch_pass_rows(url, key, updated_since=None):
    q = "card_json->>pass_status=eq.pass"
    if updated_since:
        q += "&updated_at=gt." + urllib.parse.quote(str(updated_since), safe="")
    return _select_rows(url, key, q)


def fetch_pass_vids(url, key):
    """pass 영상 vid 목록만 (증분 모드에서 새 영상·삭제를 찾는 용도, 수십 KB)."""
    rows = _select_rows(url, key, "card_json->>pass_status=eq.pass", select="vid")
    return [r["vid"] for r in rows if isinstance(r, dict) and r.get("vid")]


def fetch_rows_by_vids(url, key, vids):
    """지정한 vid 들의 pass 행만 (신규 pass 영상 실측용)."""
    rows = []
    for i in range(0, len(vids), 120):
        chunk = vids[i:i + 120]
        q = "card_json->>pass_status=eq.pass&vid=in.(" + ",".join(chunk) + ")"
        rows += _select_rows(url, key, q, paginated=False)
    return rows


def fetch_pass_watermark(url, key):
    """pass 행 중 가장 최근 updated_at (한 행만 내려받는다)."""
    path = (f"{url}/rest/v1/videos?select=updated_at&card_json->>pass_status=eq.pass"
            "&order=updated_at.desc&limit=1")
    rows = _read_json(urllib.request.Request(path, headers=_headers(key)))
    return rows[0]["updated_at"] if rows and rows[0].get("updated_at") else None


# ---- 증분 모드 상태 --------------------------------------------------------
def load_state(path):
    try:
        with open(path, encoding="utf-8") as f:
            st = json.load(f)
        if isinstance(st, dict) and st.get("version") == STATE_VERSION and isinstance(st.get("rows"), list):
            return st
    except Exception:
        pass
    return None


def save_state(path, state):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, separators=(",", ":"))
    os.replace(tmp, path)


def _parse_dt(s):
    try:
        dt = datetime.datetime.fromisoformat(str(s).replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=datetime.timezone.utc)
        return dt.astimezone(datetime.timezone.utc)
    except Exception:
        return None


def _max_updated_at(rows, fallback=None):
    """(더 이상 SEL에 updated_at을 싣지 않으므로) fallback/워터마크만 비교한다."""
    best = _parse_dt(fallback) if fallback else None
    for r in rows:
        dt = _parse_dt(r.get("ua")) if r.get("ua") else None
        if dt is not None and (best is None or dt > best):
            best = dt
    if best is None:
        return fallback
    return best.isoformat()


def fetch_rows_for_build(url, key, args, state):
    """전체 또는 증분으로 build() 입력 행과 갱신된 상태를 돌려준다."""
    now = datetime.datetime.now(datetime.timezone.utc)
    if args.incremental and not args.full and state:
        fetched_at = _parse_dt(state.get("full_fetched_at"))
        fresh = (args.full_refresh_hours <= 0 or fetched_at is None
                 or (now - fetched_at).total_seconds() <= args.full_refresh_hours * 3600)
    else:
        fresh = False

    if args.incremental and not args.full and state and fresh:
        cached = {r.get("vid"): r for r in state["rows"] if isinstance(r, dict) and r.get("vid")}
        server_vids = fetch_pass_vids(url, key)
        server_set = set(server_vids)
        new_vids = [v for v in server_vids if v not in cached]
        removed = [v for v in cached if v not in server_set]
        changed = fetch_pass_rows(url, key, updated_since=state.get("watermark")) if state.get("watermark") else []
        fresh_rows = fetch_rows_by_vids(url, key, new_vids) if new_vids else []
        watermark = fetch_pass_watermark(url, key) or state.get("watermark")
        merged = dict(cached)
        for v in removed:
            merged.pop(v, None)
        for r in fresh_rows:
            merged[r["vid"]] = r
        for r in changed:
            merged[r["vid"]] = r
        missing = [v for v in server_vids if v not in merged]
        if not missing and len(merged) == len(server_vids):
            rows = [merged[v] for v in server_vids]
            new_state = {
                "version": STATE_VERSION,
                "full_fetched_at": state["full_fetched_at"],
                "watermark": watermark,
                "rows": rows,
            }
            return rows, new_state, {
                "mode": "incremental", "pass_rows": len(server_vids), "new_vids": len(new_vids),
                "removed": len(removed), "changed_fetched": len(changed), "new_fetched": len(fresh_rows),
            }
        # 목록과 병합 결과가 어긋나면 조용히 전체 조회로 되돌린다
        print(f"[warn] 증분 병합 불일치(missing {len(missing)}, merged {len(merged)} vs server {len(server_vids)}) — 전체 조회로 전환", file=sys.stderr)

    rows = fetch_pass_rows(url, key)
    watermark = fetch_pass_watermark(url, key)
    new_state = {
        "version": STATE_VERSION,
        "full_fetched_at": now.isoformat(),
        "watermark": watermark,
        "rows": rows,
    }
    return rows, new_state, {"mode": "full", "pass_rows": len(rows)}


# ---- index.html build() / scoreOf() / pipeline() 이식 -----------------------
KEYS = (
    lambda c: -c["share"],
    lambda c: -c["vs"],
    lambda c: -c["mult"],
    lambda c: c["chv"],
)


def score_of(lst):
    m = {c["vid"]: 0.0 for c in lst}
    n = {c["vid"]: 0 for c in lst}
    for f in KEYS:
        vals = {c["vid"]: f(c) for c in lst}
        s = [c for c in lst if is_finite(vals[c["vid"]])]
        s.sort(key=lambda c: vals[c["vid"]])
        L = max(1, len(s) - 1)
        for i, c in enumerate(s):
            j = i
            while j > 0 and vals[s[j - 1]["vid"]] == vals[c["vid"]]:
                j -= 1
            m[c["vid"]] += j / L
            n[c["vid"]] += 1
    return {c["vid"]: (m[c["vid"]] / n[c["vid"]] if n[c["vid"]] else 1.0) for c in lst}


def pipeline(lst):
    p0 = score_of(lst)
    best = {}
    for x in lst:
        b = best.get(x["chid"])
        if b is None or p0[x["vid"]] < p0[b["vid"]]:
            best[x["chid"]] = x
    d = [x for x in lst if best[x["chid"]] is x]
    p = score_of(d)
    for x in d:
        x["score"] = p[x["vid"]]
    d.sort(key=lambda x: (x["score"], x["vid"]))
    return d


def prune_why(w):
    if not isinstance(w, dict):
        return None
    out = {}
    for k in WHY_KEEP:
        v = w.get(k)
        if v is None or v == "":
            continue
        if k == "comments" and isinstance(v, dict):
            c = {}
            if v.get("n") not in (None, ""):
                c["n"] = v.get("n")
            if v.get("gist") not in (None, ""):
                c["gist"] = v.get("gist")
            if c:
                out["comments"] = c
        else:
            out[k] = v
    return out or None


def to_num_or_float(x):
    v = num(x)
    return None if math.isnan(v) else v


def build(rows):
    all_rows = []
    for r in rows:
        T = ts(r.get("aa"))
        views = num(r.get("vc"))
        subs = num(r.get("sc"))
        chtot = num(r.get("chtot"))
        mult = float("nan")
        for cand in (num(r.get("mult")), num(r.get("vm")), num(r.get("cm"))):
            if is_finite(cand) and cand > 0:
                mult = cand
                break
        share = num(r.get("sh"))
        if not (is_finite(share) and share > 0):
            share = min(1.0, views / chtot) if (is_finite(chtot) and chtot > 0 and is_finite(views)) else float("nan")
        if is_finite(share) and share > 1:
            share = share / 100.0
        sec = secs(r.get("dur"))
        is_short = (sec <= 90) if is_finite(sec) else (r.get("form") == "short")
        why = r.get("why") if isinstance(r.get("why"), dict) else None
        wq = why or {}
        o = {
            "vid": r.get("vid"),
            "cat": r.get("cc") or r.get("cat") or "기타",
            "title": clean(r.get("title")) or r.get("vid"),
            "track": r.get("track"),
            "short": bool(is_short),
            "ch": clean(r.get("chn")),
            "chid": r.get("chid") or r.get("channel_id") or r.get("chn") or r.get("vid"),
            "T": T,
            "day": day_of(T) if is_finite(T) else "",
            "pub": ts(r.get("pub")),
            "joined": ts(r.get("cj")),
            "views": views,
            "subs": subs,
            "chv": num(r.get("cv")),
            "dur": r.get("dur"),
            "mult": mult,
            "share": share,
            "why": why,
            "tko": clean(wq.get("title_ko")),
            "dko": clean(wq.get("desc_ko")),
        }
        o["vs"] = views / max(1.0, subs) if is_finite(subs) else float("nan")
        all_rows.append(o)

    def e1_ok(x):
        return (is_finite(x["T"]) and x["track"] in ("kr", "en")
                and is_finite(x["subs"]) and is_finite(x["chv"]) and is_finite(x["views"])
                and is_finite(x["pub"]) and is_finite(x["joined"])
                and x["pub"] >= x["T"] - 30 * 864e5 and x["views"] >= (2e4 if x["short"] else 1e4)
                and x["joined"] >= x["T"] - 365 * 864e5 and is_finite(x["mult"]) and x["mult"] >= 3)

    E1 = [x for x in all_rows if e1_ok(x)]
    pool = pipeline(E1)
    K = math.ceil(len(pool) * 3 / 10)
    thr = pool[K - 1]["score"] if K else -1
    items1 = [x for x in pool if x["score"] <= thr]
    used = set()
    for x in items1:
        used.add(x["day"] + "|" + x["vid"])
        used.add(x["day"] + "|c|" + x["chid"])
    E2 = [x for x in E1 if x["joined"] >= x["T"] - 90 * 864e5
          and (x["day"] + "|" + x["vid"]) not in used
          and (x["day"] + "|c|" + x["chid"]) not in used]
    items2 = pipeline(E2)

    days = {}
    for x in all_rows:
        if x["day"] and x["day"] not in days:
            days[x["day"]] = {"n1": 0, "n2": 0}
    for x in items1:
        days[x["day"]]["n1"] += 1
    for x in items2:
        days[x["day"]]["n2"] += 1

    def int_or_none(v):
        return int(round(v)) if is_finite(v) else None

    def pack_item(x):
        return {
            "v": x["vid"], "c": x["cat"], "t": x["title"], "k": x["track"], "s": 1 if x["short"] else 0,
            "ch": x["ch"], "id": x["chid"], "d": x["day"],
            "T": int_or_none(x["T"]), "p": int_or_none(x["pub"]), "j": int_or_none(x["joined"]),
            "w": int_or_none(x["views"]), "sb": int_or_none(x["subs"]), "cv": int_or_none(x["chv"]),
            "du": x["dur"], "m": to_num_or_float(x["mult"]), "vs": to_num_or_float(x["vs"]),
            "sh": to_num_or_float(x["share"]), "sc": round(x["score"], 8),
            "tk": x["tko"], "dk": x["dko"], "y": prune_why(x["why"]),
        }

    def pack_pool(x):
        return {
            "v": x["vid"], "c": x["cat"], "t": x["title"], "ch": x["ch"], "id": x["chid"],
            "w": int_or_none(x["views"]), "m": to_num_or_float(x["mult"]), "k": x["track"],
            "s": 1 if x["short"] else 0, "sc": round(x["score"], 8), "d": x["day"],
        }

    now = datetime.datetime.now(KST)
    return {
        "generated": now.isoformat(timespec="seconds"),
        "source_rows": len(rows),
        "pool_count": len(pool),
        "items1_count": len(items1),
        "items2_count": len(items2),
        "days": {k: days[k] for k in sorted(days)},
        "items1": [pack_item(x) for x in items1],
        "items2": [pack_item(x) for x in items2],
        "pool": [pack_pool(x) for x in pool],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="파일을 쓰지 않고 요약만 출력")
    ap.add_argument("--out", default=OUT_FILE)
    ap.add_argument("--incremental", action="store_true",
                    help="로컬 상태(data/.live_cache_src.json)를 재사용해 목록·바뀐 행만 받는다(24시간마다 전체 재조회)")
    ap.add_argument("--full", action="store_true", help="--incremental 이어도 전체 조회")
    ap.add_argument("--state", default=STATE_FILE, help="증분 상태 파일 경로")
    ap.add_argument("--full-refresh-hours", type=float, default=FULL_REFRESH_HOURS,
                    help="증분 모드에서 전체 재조회 주기(시간, 0=안 함)")
    args = ap.parse_args()

    url, key = load_credentials()
    state = load_state(args.state)
    rows, new_state, sync = fetch_rows_for_build(url, key, args, state)
    data = build(rows)
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    if not args.check:
        os.makedirs(os.path.dirname(args.out), exist_ok=True)
        tmp = args.out + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(blob)
        os.replace(tmp, args.out)
        save_state(args.state, new_state)
        try:
            beat("live_cache", detail={
                "source_rows": data["source_rows"], "pool": data["pool_count"],
                "items1": data["items1_count"], "items2": data["items2_count"],
                "bytes": len(blob.encode("utf-8")), "mode": sync.get("mode"),
            })
        except Exception:
            pass
    print(json.dumps({
        "generated": data["generated"], "source_rows": data["source_rows"],
        "pool": data["pool_count"], "items1": data["items1_count"], "items2": data["items2_count"],
        "bytes": len(blob.encode("utf-8")), "out": None if args.check else args.out,
        "days_latest": (list(data["days"].keys()) or [""])[-1],
        "sync": sync,
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
