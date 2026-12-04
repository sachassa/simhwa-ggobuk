#!/usr/bin/env python3
"""
🧭 전략 화면 데이터 → Supabase `public.strategies` 동기화.

원본은 저장소의 두 파일이다. 화면이 실제로 그리는 데이터를 그대로 읽어서 올린다.
  · strategy/index.html  → `var STRATS = [...]` (전략 카드: 방구석·해외 …)
  · strategy/playbooks.js → `var LF = {...}` (롱폼 포맷 확장), `var STAR = {...}` (스타·셀럽)
                            + STAR_TPL / STAR_FMT_OPTS (대본 뼈대 생성기 데이터)

규칙
- 멱등 upsert (`on_conflict=id`). 내용이 그대로인 행은 건드리지 않고, 바뀐 행만
  `updated_at = now()` 로 덮어쓴다. → updated_at 이 "마지막 내용 변경 시각"이 된다.
- `rule`(실전 판독 기준 b1·b2)은 2026-12-04 다워니님 지시로 화면·DB 모두에서 제외한다.
- 화면에서 사라진 id 는 기본적으로 지우지 않고 "DB에만 있음"으로 보고만 한다.
  정말 지우려면 `--prune`.
- 접속 정보는 환경변수 SUPABASE_URL / SUPABASE_SECRET_KEY, 없으면 config/supabase.json.

사용
  python3 scripts/sync_strategies.py               # 추출 + DB 반영
  python3 scripts/sync_strategies.py --dry-run     # 추출 결과만 표로 출력 (DB 안 씀)
  python3 scripts/sync_strategies.py --check       # DB 현재 상태와 비교만 (쓰지 않음)
  python3 scripts/sync_strategies.py --prune       # 화면에서 빠진 id 를 DB에서도 삭제
"""
import argparse
import datetime
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

import esprima

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HTML_FILE = os.path.join(REPO_ROOT, "strategy", "index.html")
PB_FILE = os.path.join(REPO_ROOT, "strategy", "playbooks.js")
CONFIG_FILE = os.path.abspath(os.path.join(REPO_ROOT, "..", "..", "config", "supabase.json"))
TABLE = "strategies"
TIMEOUT = 20

# DB에 넣지 않는 카테고리 (2026-12-04 지시: rule=실전 판독 기준 제외)
EXCLUDE_CATS = {"rule"}

# 플레이북 정의: (row id, category, category_label, JS 변수, 제목, 부제)
PLAYBOOKS = [
    ("pb_longform", "playbook_longform", "🎬 롱폼 포맷 확장", "LF",
     "롱폼 포맷 확장 설계도", "타 장르 역설계 4단계 · 확장 포맷 5선 · 변주 매트릭스 · 4번째 템플릿 워크시트"),
    ("pb_star", "playbook_star", "🌟 스타·셀럽 플레이북", "STAR",
     "스타·셀럽 롱폼 플레이북", "4단계 서사 공식 · 포맷 5선 · 클릭률/편집/오디오 디테일 · 대본 뼈대 생성기"),
]
# pb_star payload 에 함께 담는 생성기 데이터
STAR_EXTRAS = ["STAR_TPL", "STAR_FMT_OPTS"]

CAT_ORDER = {"bang": 0, "rule": 1, "global": 2, "playbook_longform": 3, "playbook_star": 4}


# ───────────────────────── JS 리터럴 추출 ─────────────────────────
def _skip(src, i):
    """문자열/주석/템플릿 안이면 그 끝 다음 위치를 돌려준다. 아니면 -1."""
    c = src[i]
    if c in "'\"":
        q, j = c, i + 1
        while j < len(src):
            if src[j] == "\\":
                j += 2
                continue
            if src[j] == q:
                return j + 1
            j += 1
        return len(src)
    if c == "`":
        j = i + 1
        while j < len(src):
            if src[j] == "\\":
                j += 2
                continue
            if src[j] == "`":
                return j + 1
            j += 1
        return len(src)
    if src.startswith("//", i):
        j = src.find("\n", i)
        return len(src) if j < 0 else j + 1
    if src.startswith("/*", i):
        j = src.find("*/", i + 2)
        return len(src) if j < 0 else j + 2
    return -1


def js_literal(src, name, where):
    """`var NAME = <배열/객체 리터럴>` 의 리터럴을 Python 값으로 돌려준다."""
    m = re.search(r"(?:^|[;\s])(?:var|let|const)\s+" + re.escape(name) + r"\s*=\s*", src)
    if not m:
        raise SystemExit(f"[{where}] `var {name} = ...` 를 찾지 못했습니다.")
    start = m.end()
    opener = src[start]
    if opener not in "[{":
        raise SystemExit(f"[{where}] {name} 값이 배열/객체 리터럴이 아닙니다: {opener!r}")
    closer = "]" if opener == "[" else "}"
    depth, j = 0, start
    while j < len(src):
        nxt = _skip(src, j)
        if nxt >= 0:
            j = nxt
            continue
        c = src[j]
        if c == opener:
            depth += 1
        elif c == closer:
            depth -= 1
            if depth == 0:
                j += 1
                break
        j += 1
    lit = src[start:j]
    try:
        node = esprima.parseScript("(" + lit + ")").body[0].expression
    except Exception as exc:  # pragma: no cover
        raise SystemExit(f"[{where}] {name} 리터럴 파싱 실패: {exc}")
    return _to_py(node)


def _to_py(n):
    t = n.type
    if t == "ArrayExpression":
        return [_to_py(x) for x in n.elements]
    if t == "ObjectExpression":
        out = {}
        for p in n.properties:
            if p.type != "Property":  # spread 등은 데이터에 없다
                continue
            key = p.key.name if p.key.type == "Identifier" else p.key.value
            out[str(key)] = _to_py(p.value)
        return out
    if t == "Literal":
        return n.value
    if t == "TemplateLiteral":
        # `${star}` 같은 자리표시자는 글자 그대로 남긴다 (생성기 템플릿 원문 보존)
        parts = []
        for i, q in enumerate(n.quasis):
            parts.append(q.value.cooked if q.value else "")
            if i < len(n.expressions):
                ex = n.expressions[i]
                parts.append("${" + (ex.name if ex.type == "Identifier" else "…") + "}")
        return "".join(parts)
    if t == "FunctionExpression" and n.body.type == "BlockStatement" and n.body.body:
        # `function (star, kw) { return `...`; }` → 템플릿 원문 문자열
        ret = n.body.body[0]
        if ret.type == "ReturnStatement" and ret.argument is not None:
            return _to_py(ret.argument)
    if t == "UnaryExpression" and n.operator == "-":
        return -_to_py(n.argument)
    if t == "Identifier" and n.name in ("true", "false", "null"):
        return {"true": True, "false": False, "null": None}[n.name]
    raise SystemExit(f"지원하지 않는 JS 노드: {t}")


# ───────────────────────── 행 만들기 ─────────────────────────
def build_rows():
    html = open(HTML_FILE, encoding="utf-8").read()
    cards = js_literal(html, "STRATS", "strategy/index.html")

    rows, skipped = [], []
    for s in cards:
        cat = s.get("cat")
        if cat in EXCLUDE_CATS:
            skipped.append(s.get("id"))
            continue
        payload = {k: s[k] for k in ("catCls", "badges", "kv", "ck") if k in s}
        if s.get("linkLabel"):
            payload["linkLabel"] = s["linkLabel"]
        payload["origin"] = "strategy/index.html"
        rows.append({
            "id": s["id"],
            "category": cat,
            "category_label": s.get("catName") or cat,
            "sort_order": 0,  # 아래에서 채운다
            "title": s["title"],
            "subtitle": s.get("sub") or None,
            "video_id": s.get("vid") or None,
            "video_url": s.get("link") or None,
            "payload": payload,
        })

    if os.path.exists(PB_FILE):
        pb_src = open(PB_FILE, encoding="utf-8").read()
        for rid, cat, label, var, title, subtitle in PLAYBOOKS:
            data = js_literal(pb_src, var, "strategy/playbooks.js")
            payload = {"playbook": rid, "var": var, "sections": data, "origin": "strategy/playbooks.js"}
            extras = {}
            for ev in (STAR_EXTRAS if rid == "pb_star" else []):
                try:
                    extras[ev] = js_literal(pb_src, ev, "strategy/playbooks.js")
                except SystemExit:
                    pass  # 생성기 데이터가 없으면 payload 만 올린다
            if extras:
                payload["extras"] = extras
            rows.append({
                "id": rid,
                "category": cat,
                "category_label": label,
                "sort_order": 0,
                "title": title,
                "subtitle": subtitle,
                "video_id": None,
                "video_url": None,
                "payload": payload,
            })

    # 정렬: 카테고리 등장 순서 그대로, 그 안에서는 카드 배열 순서
    rows.sort(key=lambda r: (CAT_ORDER.get(r["category"], 99), 0))
    for i, r in enumerate(rows, start=1):
        r["sort_order"] = i
    return rows, skipped


def counts(rows):
    c = {}
    for r in rows:
        c[r["category"]] = c.get(r["category"], 0) + 1
    return c


def checks_of(row):
    ck = (row.get("payload") or {}).get("ck")
    return len(ck) if isinstance(ck, list) else 0


# ───────────────────────── PostgREST ─────────────────────────
def sb_conf():
    url = os.environ.get("SUPABASE_URL", "").rstrip("/")
    key = os.environ.get("SUPABASE_SECRET_KEY", "")
    if url and key:
        return url, key
    cfg = json.load(open(CONFIG_FILE, encoding="utf-8"))
    return (cfg.get("url") or "").rstrip("/"), cfg.get("secret_key") or ""


def rest(method, path, body=None, prefer=None, url=None, key=None):
    if not url or not key:
        url, key = sb_conf()
    headers = {"apikey": key, "Authorization": f"Bearer {key}", "Content-Type": "application/json"}
    if prefer:
        headers["Prefer"] = prefer
    data = None if body is None else json.dumps(body, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(f"{url}/rest/v1/{path}", data=data, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            raw = r.read()
            return json.loads(raw) if raw.strip() else []
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")[:600]
        hint = ""
        if exc.code in (401, 403):
            hint = ("\n  → 쓰기 권한 문제입니다. scripts/sql/create_strategies.sql 의 "
                    "grant all on public.strategies to service_role; 를 실행했는지 확인하세요.")
        raise SystemExit(f"[supabase] {method} {path} → HTTP {exc.code} {detail}{hint}")


def norm(row):
    keep = ("id", "category", "category_label", "sort_order", "title", "subtitle",
            "video_id", "video_url", "payload")
    return json.dumps({k: row.get(k) for k in keep}, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def sync(rows, dry_run=False, check=False, prune=False):
    url, key = sb_conf()
    if not url or not key:
        raise SystemExit("SUPABASE_URL / SUPABASE_SECRET_KEY 가 없습니다(config/supabase.json 확인).")
    sel = "id,category,category_label,sort_order,title,subtitle,video_id,video_url,payload,updated_at"
    existing = {r["id"]: r for r in rest("GET", f"{TABLE}?select={sel}&order=sort_order.asc", url=url, key=key)}

    local = {r["id"]: r for r in rows}
    changed = [r for r in rows if r["id"] not in existing or norm(existing[r["id"]]) != norm(r)]
    stale = [i for i in existing if i not in local]

    print(f"· 원본 {len(rows)}행 / DB {len(existing)}행 → 새로·변경 {len(changed)}행, "
          f"DB에만 있음 {len(stale)}행")
    if dry_run or check:
        for r in rows:
            flag = "=" if r["id"] in existing and norm(existing[r["id"]]) == norm(r) else ("+" if r["id"] not in existing else "~")
            print(f"  {flag} {r['sort_order']:>2} {r['id']:<14} {r['category']:<18} 체크 {checks_of(r):>2}  {r['title'][:44]}")
        if stale:
            print("  화면에 없는 id(DB에만):", ", ".join(stale))
        return {"rows": len(rows), "db_rows": len(existing), "changed": len(changed), "stale": stale, "written": 0}

    if changed:
        now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)
        body = [dict(r, updated_at=now.isoformat().replace("+00:00", "Z")) for r in changed]
        rest("POST", f"{TABLE}?on_conflict=id", body,
             prefer="resolution=merge-duplicates,return=minimal", url=url, key=key)

    deleted = 0
    if stale and prune:
        ids = ",".join(sorted(stale))
        rest("DELETE", f"{TABLE}?id=in.({urllib.parse.quote(ids)})", url=url, key=key)
        deleted = len(stale)

    # 하트비트 (실패해도 본 작업은 성공)
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from db_heartbeat import beat
        beat("sync_strategies", detail={"rows": len(rows), "changed": len(changed),
                                        "categories": counts(rows), "deleted": deleted})
    except Exception as exc:  # pragma: no cover
        print(f"[heartbeat] 건너뜀: {exc}", file=sys.stderr)

    return {"rows": len(rows), "db_rows": len(existing), "changed": len(changed),
            "stale": stale, "written": len(changed), "deleted": deleted}


def main():
    ap = argparse.ArgumentParser(description="전략 화면 데이터를 Supabase strategies 로 동기화")
    ap.add_argument("--dry-run", action="store_true", help="추출 결과만 출력 (DB 안 씀)")
    ap.add_argument("--check", action="store_true", help="DB와 비교만 (쓰지 않음)")
    ap.add_argument("--prune", action="store_true", help="화면에서 빠진 id 를 DB에서도 삭제")
    ap.add_argument("--json", action="store_true", help="결과를 JSON 한 줄로 출력")
    args = ap.parse_args()

    rows, skipped = build_rows()
    c = counts(rows)
    if not args.json:
        print(f"· 추출: {len(rows)}행  " + " · ".join(f"{k} {v}" for k, v in c.items()))
        if skipped:
            print(f"· 제외(카테고리 rule): {', '.join(skipped)}")

    result = sync(rows, dry_run=args.dry_run, check=args.check, prune=args.prune)
    result["categories"] = c
    result["skipped"] = skipped
    if args.json:
        print(json.dumps(result, ensure_ascii=False))
    elif not (args.dry_run or args.check):
        print(f"· 반영 완료: {result['written']}행 upsert" + (f", {result['deleted']}행 삭제" if result.get("deleted") else ""))
        url, key = sb_conf()
        now_rows = rest("GET", f"{TABLE}?select=id", url=url, key=key)
        print(f"· DB 현재 {len(now_rows)}행")


if __name__ == "__main__":
    main()
