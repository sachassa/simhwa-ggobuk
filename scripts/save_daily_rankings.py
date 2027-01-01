#!/usr/bin/env python3
"""
날짜별·탭별 순위 DB 적재 (Supabase daily_rankings)

data/{YYYY-MM-DD}.json 한 회차를 읽어 탭별 순위 스냅샷을 만들어
Supabase `daily_rankings` 테이블에 upsert 하고, 전일 대비 순위 변동을 계산한다.

  python3 scripts/save_daily_rankings.py --date 2026-12-03
  python3 scripts/save_daily_rankings.py --date 2026-12-03 2026-12-02   # 날짜 순서대로
  python3 scripts/save_daily_rankings.py --all                          # data/*.json 전체
  python3 scripts/save_daily_rankings.py --date 2026-12-03 --dry-run    # DB에 안 쓰고 요약만
  python3 scripts/save_daily_rankings.py --date 2026-12-03 --csv /tmp/x.tsv  # 탭 구분 TSV로 내보내기

규칙 (2026-12-04 확정)
- 한 영상은 그 회차에 실제로 보이는 탭 한 곳에만 들어간다.
  우선순위: monster > vph > new5 > dash > tab1 (index.html 의 dedupeTabs() 와 같은 순서).
- 순위(rank)는 탭 안에서 배수(mult) 내림차순, `vph` 탭만 vph 내림차순. 동률은 조회수 내림차순, 그다음 영상ID.
- rank_diff = 전일 순위 - 오늘 순위 (양수 = 순위 상승). status = NEW | REENTRY | UP | DOWN | SAME.
  · UP/DOWN/SAME: 전일 같은 탭에 같은 영상이 있었던 경우
  · NEW: 이전 회차 어디에도 없던 영상
  · REENTRY: 전일에는 없다가 그 이전 회차에는 있던 영상
- 전일 = daily_rankings 에 이미 적재된 report_date 중 오늘보다 작은 가장 최근 날짜.

환경변수: SUPABASE_URL / SUPABASE_SECRET_KEY (없으면 작업 폴더의 config/supabase.json 사용)
"""
import argparse
import csv
import glob
import gzip
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone, timedelta

try:  # 실행 완료 시각(sync_status 하트비트) — 실패해도 적재는 계속한다
    from db_heartbeat import beat
except Exception:  # pragma: no cover
    def beat(*args, **kwargs):
        return False

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_FILE = os.path.abspath(os.path.join(REPO_ROOT, "..", "..", "config", "supabase.json"))
KST = timezone(timedelta(hours=9))

# 탭 우선순위 (앞이 먼저 가져간다) — index.html dedupeTabs() 와 동일
TAB_ORDER = ["monster", "vph", "new5", "dash", "tab1"]
GROUP_KEYS = {"monster": "monster_groups", "vph": "vph_groups", "new5": "new_groups", "tab1": "groups"}
VID_RE = re.compile(r"watch\?v=([A-Za-z0-9_-]{11})")
TABLE = "daily_rankings"


# ---------------------------------------------------------------- supabase
def sb_conf():
    url = os.environ.get("SUPABASE_URL", "").rstrip("/")
    key = os.environ.get("SUPABASE_SECRET_KEY", "")
    if url and key:
        return url, key
    if os.path.exists(CONFIG_FILE):
        cfg = json.load(open(CONFIG_FILE, encoding="utf-8"))
        url = (cfg.get("url") or "").rstrip("/")
        key = cfg.get("secret_key") or cfg.get("service_key") or ""
        if url and key:
            return url, key
    return "", ""


def sb_request(url, key, path, method="GET", body=None, prefer=None, timeout=60):
    headers = {"apikey": key, "Authorization": "Bearer " + key, "Content-Type": "application/json",
               "Accept-Encoding": "gzip"}
    if prefer:
        headers["Prefer"] = prefer
    data = json.dumps(body, ensure_ascii=False).encode() if body is not None else None
    req = urllib.request.Request(url + path, data=data, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw_bytes = r.read()
            if "gzip" in (r.headers.get("Content-Encoding") or "").lower():
                raw_bytes = gzip.decompress(raw_bytes)
            raw = raw_bytes.decode() or "null"
            return r.status, json.loads(raw) if raw.strip().startswith(("[", "{")) else raw
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="replace")[:400]
        if e.code in (401, 403):
            raise SystemExit(
                f"{TABLE} 접근 권한이 없다({e.code}). Supabase SQL Editor에서 아래를 1회 실행한다.\n"
                f"  grant all on public.{TABLE} to service_role;\n  (원본: scripts/sql/create_daily_rankings.sql)\n{body}")
        raise


def q(value):
    return urllib.parse.quote(str(value), safe=",()*:.->")


# ---------------------------------------------------------------- build rows
def load_payload(date):
    path = os.path.join(REPO_ROOT, "data", f"{date}.json")
    if not os.path.exists(path):
        raise SystemExit(f"데이터 파일이 없다: {path}")
    return json.load(open(path, encoding="utf-8"))


def tab_membership(payload):
    """vid -> tab (중복은 TAB_ORDER 우선순위로 한 곳만)"""
    card_ids = {c["vid"] for c in payload.get("cards", [])}
    hits = {tab: set() for tab in TAB_ORDER}
    for tab in TAB_ORDER:
        if tab == "dash":
            htmls = [payload.get("dash", {}).get("html", "")]
        else:
            htmls = [g.get("html", "") for g in payload.get(GROUP_KEYS[tab], [])]
        for h in htmls:
            for vid in VID_RE.findall(h or ""):
                if vid in card_ids:
                    hits[tab].add(vid)
    owner = {}
    for tab in TAB_ORDER:
        for vid in hits[tab]:
            owner.setdefault(vid, tab)
    return owner


def _num(value, cast=float):
    try:
        if value is None or value == "":
            return None
        return cast(value)
    except (TypeError, ValueError):
        return None


def _date(value):
    if not value:
        return None
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", str(value))
    return f"{m.group(1)}-{m.group(2)}-{m.group(3)}" if m else None


def build_rows(date):
    payload = load_payload(date)
    cards = {c["vid"]: c for c in payload.get("cards", [])}
    owner = tab_membership(payload)

    rows = []
    for tab in TAB_ORDER:
        vids = [v for v, t in owner.items() if t == tab]
        if not vids:
            continue
        ranked = []
        for vid in vids:
            c = cards[vid]
            views = _num(c.get("views"), int) or 0
            ratio = _num(c.get("mult"))
            age = _num(c.get("age"), float)
            vph = _num(c.get("vph"))
            if vph is None and age and age > 0:
                vph = round(views / age, 1)
            ranked.append({
                "report_date": date,
                "tab": tab,
                "video_id": vid,
                "channel_name": c.get("ch"),
                "title": (c.get("title") or "").strip(),
                "category": c.get("cat"),
                "views": views,
                "ratio": ratio,
                "vph": vph,
                "duration_sec": _num(c.get("sec"), int),
                "is_domestic": (c.get("track") == "kr"),
                "joined_at": _date(c.get("joined")),
                "uploaded_at": _date(c.get("uploaded") or c.get("date")),
                "rank_diff": None,
                "status": None,
                "updated_at": datetime.now(KST).isoformat(timespec="seconds"),
                "_sort_vph": vph if vph is not None else -1.0,
                "_sort_ratio": ratio if ratio is not None else -1.0,
                "_sort_views": views,
            })
        ranked.sort(key=lambda r: (-(r["_sort_vph"] if tab == "vph" else r["_sort_ratio"]),
                                   -r["_sort_views"], r["video_id"]))
        for i, r in enumerate(ranked, 1):
            r["rank"] = i
            rows.append(r)
    return payload, rows


# ---------------------------------------------------------------- rank diff
def fetch_history(url, key, date):
    """전일 행과 그 이전 등장 영상 집합"""
    path = (f"/rest/v1/{TABLE}?select=report_date,tab,video_id,rank"
            f"&report_date=lt.{date}&order=report_date.desc&limit=1")
    try:
        _, rows = sb_request(url, key, path)
    except urllib.error.HTTPError as e:
        if e.code in (404, 400):
            return None, {}, set()
        raise
    if not rows:
        return None, {}, set()
    prev_date = rows[0]["report_date"]
    _, prev_rows = sb_request(
        url, key,
        f"/rest/v1/{TABLE}?select=tab,video_id,rank&report_date=eq.{prev_date}&limit=5000")
    prev = {(r["tab"], r["video_id"]): r["rank"] for r in prev_rows}
    _, older = sb_request(
        url, key,
        f"/rest/v1/{TABLE}?select=video_id&report_date=lt.{prev_date}&limit=20000")
    return prev_date, prev, {r["video_id"] for r in older}


def apply_diff(rows, prev, older_vids):
    for r in rows:
        key = (r["tab"], r["video_id"])
        if key in prev:
            diff = prev[key] - r["rank"]
            r["rank_diff"] = diff
            r["status"] = "UP" if diff > 0 else ("DOWN" if diff < 0 else "SAME")
        else:
            r["rank_diff"] = None
            r["status"] = "REENTRY" if r["video_id"] in older_vids else "NEW"


# ---------------------------------------------------------------- write
PUBLIC_COLS = ["report_date", "tab", "rank", "video_id", "channel_name", "title", "category",
               "views", "ratio", "vph", "duration_sec", "is_domestic", "joined_at",
               "uploaded_at", "rank_diff", "status", "updated_at"]


def to_public(rows):
    return [{k: r[k] for k in PUBLIC_COLS} for r in rows]


def upsert(url, key, rows, chunk=200):
    done = 0
    for i in range(0, len(rows), chunk):
        part = rows[i:i + chunk]
        sb_request(url, key, f"/rest/v1/{TABLE}?on_conflict=report_date,tab,video_id",
                   method="POST", body=part,
                   prefer="resolution=merge-duplicates,return=minimal")
        done += len(part)
    return done


def write_csv(path, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", quoting=csv.QUOTE_MINIMAL)
        w.writerow(PUBLIC_COLS)
        for r in rows:
            w.writerow(["" if r[c] is None else r[c] for c in PUBLIC_COLS])
    return path


def summarize(date, rows):
    by_tab = {}
    for r in rows:
        t = by_tab.setdefault(r["tab"], {"n": 0, "status": {}})
        t["n"] += 1
        t["status"][r["status"]] = t["status"].get(r["status"], 0) + 1
    print(f"[{date}] rows={len(rows)}")
    for tab in TAB_ORDER:
        if tab in by_tab:
            st = ", ".join(f"{k} {v}" for k, v in sorted(by_tab[tab]["status"].items()))
            print(f"  {tab:8s} {by_tab[tab]['n']:4d}  {st}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", nargs="*", help="YYYY-MM-DD (여러 개면 날짜 오름차순으로 처리)")
    ap.add_argument("--all", action="store_true", help="data/*.json 전체")
    ap.add_argument("--dry-run", action="store_true", help="DB에 쓰지 않는다")
    ap.add_argument("--csv", help="탭 구분 TSV로 내보낼 경로")
    args = ap.parse_args()

    if args.all:
        dates = sorted(os.path.splitext(os.path.basename(p))[0]
                       for p in glob.glob(os.path.join(REPO_ROOT, "data", "*.json"))
                       if re.match(r"\d{4}-\d{2}-\d{2}$", os.path.splitext(os.path.basename(p))[0]))
    elif args.date:
        dates = sorted(args.date)
    else:
        dates = [datetime.now(KST).strftime("%Y-%m-%d")]

    url, key = sb_conf()
    if not args.dry_run and not args.csv and not (url and key):
        raise SystemExit("SUPABASE_URL / SUPABASE_SECRET_KEY 가 없다(config/supabase.json 확인).")

    all_rows = []
    written_dates = []
    written_rows = 0
    for date in dates:
        _, rows = build_rows(date)
        if args.csv or args.dry_run:
            prev_date, prev, older = None, {}, set()
            if url and key:
                try:
                    prev_date, prev, older = fetch_history(url, key, date)
                except urllib.error.HTTPError as e:
                    print(f"  (전일 조회 실패 {e.code}: {TABLE} 테이블이 아직 없을 수 있다)", file=sys.stderr)
            if prev_date:
                print(f"  전일 = {prev_date}")
            apply_diff(rows, prev, older)
            summarize(date, rows)
            all_rows += rows
        else:
            try:
                prev_date, prev, older = fetch_history(url, key, date)
            except urllib.error.HTTPError as e:
                if e.code in (404, 400):
                    raise SystemExit(
                        f"{TABLE} 테이블을 읽을 수 없다({e.code}).\n"
                        "scripts/sql/create_daily_rankings.sql 를 Supabase SQL Editor에서 1회 실행한 뒤 다시 돌린다.")
                raise
            apply_diff(rows, prev, older)
            n = upsert(url, key, to_public(rows))
            summarize(date, rows)
            written_dates.append(date)
            written_rows += n
            print(f"  → {TABLE} upsert {n}행 완료 (전일 {prev_date or '없음'})")

    if args.csv:
        print("CSV:", write_csv(args.csv, to_public(all_rows) if all_rows else []), len(all_rows), "rows")

    if not args.dry_run and not args.csv:
        beat("save_daily_rankings", detail={"dates": written_dates, "rows": written_rows})


if __name__ == "__main__":
    main()
