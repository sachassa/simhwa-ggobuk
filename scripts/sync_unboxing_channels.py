#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🎁 대리깡·랜덤박스 채널 목록 → Supabase `public.unboxing_channels` 적재.

원본은 저장소의 `data/unboxing_channels.json` 이다(사이트 탭이 읽는 파일과 같은 것).
2026-12-18 한국 채널 전수 수집 + 자동 분류 → 2026-12-19 오분류 제거·품목 보완 정제 결과를 그대로 올린다.

규칙
- 멱등 upsert (`on_conflict=cid`). 같은 cid 는 덮어쓰고, 새 채널은 새로 들어간다.
- 테이블이 없으면(404 PGRST205) 아무것도 쓰지 않고, 만들어야 할 SQL 경로를 알려준다.
  DDL 은 이 스크립트로 못 한다 — Supabase REST(PostgREST)는 테이블 생성 권한이 없다.
  Supabase 대시보드 → SQL Editor 에서 `docs/sql/create_unboxing_channels.sql` 을 한 번 실행하면 된다.
- 접속 정보는 환경변수 SUPABASE_URL / SUPABASE_SECRET_KEY, 없으면 config/supabase.json.

사용
  python3 scripts/sync_unboxing_channels.py              # 실제 적재
  python3 scripts/sync_unboxing_channels.py --dry-run    # 보낼 행만 세어 봄 (DB 안 씀)
  python3 scripts/sync_unboxing_channels.py --check      # 테이블 존재/현재 행 수만 확인
  python3 scripts/sync_unboxing_channels.py --batch 100  # 한 번에 보내는 행 수
"""
import argparse
import datetime
import gzip
import json
import os
import sys
import urllib.error
import urllib.request

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_FILE = os.path.join(REPO_ROOT, "data", "unboxing_channels.json")
CONFIG_FILE = os.path.abspath(os.path.join(REPO_ROOT, "..", "..", "config", "supabase.json"))
TABLE = "unboxing_channels"
TIMEOUT = 30

# JSON 키 → 컬럼 이름 (desc 는 SQL 예약어라 description 으로 바꾼다)
COLS = ["cid", "name", "name_prev", "handle", "url", "cat", "catfull", "country", "country_name",
        "subs", "subs_t", "videos", "type", "form", "live", "live90", "last_live", "last_upload",
        "next_live", "items", "links", "cnote", "desc", "title", "vid", "created", "tier"]
RENAME = {"desc": "description"}


def load_config():
    url = os.environ.get("SUPABASE_URL")
    key = os.environ.get("SUPABASE_SECRET_KEY")
    if not (url and key):
        with open(CONFIG_FILE) as f:
            cfg = json.load(f)
        url = url or cfg["url"]
        key = key or cfg["secret_key"]
    return url.rstrip("/"), key


def req(url, key, path, method="GET", body=None, prefer=None):
    r = urllib.request.Request(url + path, data=body, method=method)
    r.add_header("apikey", key)
    r.add_header("Authorization", "Bearer " + key)
    r.add_header("Content-Type", "application/json")
    r.add_header("Accept-Encoding", "gzip")
    if prefer:
        r.add_header("Prefer", prefer)
    try:
        with urllib.request.urlopen(r, timeout=TIMEOUT) as resp:
            raw = resp.read()
            if "gzip" in (resp.headers.get("Content-Encoding") or "").lower():
                raw = gzip.decompress(raw)
            return resp.status, (json.loads(raw) if raw else None)
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "ignore")


def table_state(url, key):
    code, body = req(url, key, f"/rest/v1/{TABLE}?select=cid&limit=1")
    if code == 200:
        code2, body2 = req(url, key, f"/rest/v1/{TABLE}?select=cid", method="HEAD",
                           prefer="count=exact")
        return True, None
    if code == 404 or (isinstance(body, str) and "PGRST205" in body):
        return False, body
    raise RuntimeError(f"테이블 확인 실패 {code}: {str(body)[:200]}")


def count_rows(url, key):
    r = urllib.request.Request(url + f"/rest/v1/{TABLE}?select=cid", method="HEAD")
    r.add_header("apikey", key)
    r.add_header("Authorization", "Bearer " + key)
    r.add_header("Prefer", "count=exact")
    with urllib.request.urlopen(r, timeout=TIMEOUT) as resp:
        cr = resp.headers.get("Content-Range", "")
    return cr.split("/")[-1] if "/" in cr else "?"


def to_row(c, surveyed="2026-12-18"):
    row = {}
    for k in COLS:
        v = c.get(k)
        if k == "desc":
            v = c.get("desc")
        if k in ("last_live", "last_upload", "created"):
            v = v or None
        if k in ("items", "links"):
            v = [x for x in (v or []) if x]
        if k == "live":
            v = bool(v)
        row[RENAME.get(k, k)] = v
    row["surveyed"] = surveyed
    row["updated_at"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    return row


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--batch", type=int, default=200)
    args = ap.parse_args()

    url, key = load_config()
    doc = json.load(open(DATA_FILE, encoding="utf-8"))
    surveyed = doc["meta"].get("surveyed", "2026-12-18")
    rows = [to_row(c, surveyed) for c in doc["channels"]]
    print(f"원본 {DATA_FILE}: {len(rows)}개 채널 (meta.total={doc['meta'].get('total')})")

    if args.dry_run:
        print("dry-run: 보낼 행", len(rows))
        print("예시 행:", json.dumps(rows[0], ensure_ascii=False)[:400])
        print("컬럼:", sorted(rows[0].keys()))
        return 0

    exists, err = table_state(url, key)
    if not exists:
        print(f"\n[!] public.{TABLE} 테이블이 없습니다 (404 PGRST205).")
        print("    Supabase REST 로는 테이블을 만들 수 없습니다. 한 번만 아래 SQL 을 실행해 주세요:")
        print("    · Supabase 대시보드 → SQL Editor → docs/sql/create_unboxing_channels.sql 전체 붙여넣고 Run")
        print("    · 그 뒤 다시 이 스크립트를 실행하면 적재됩니다.")
        return 2
    print(f"테이블 확인 OK · 현재 행 {count_rows(url, key)}개")

    if args.check:
        return 0

    sent = 0
    for i in range(0, len(rows), args.batch):
        chunk = rows[i:i + args.batch]
        body = json.dumps(chunk, ensure_ascii=False).encode("utf-8")
        code, res = req(url, key, f"/rest/v1/{TABLE}?on_conflict=cid", method="POST", body=body,
                        prefer="resolution=merge-duplicates,return=minimal")
        if code not in (200, 201, 204):
            print(f"[x] {i}~{i+len(chunk)} 실패 {code}: {str(res)[:400]}")
            return 1
        sent += len(chunk)
        print(f"  upsert {sent}/{len(rows)}")
    print(f"완료: {sent}행 upsert · 테이블 현재 {count_rows(url, key)}행")
    return 0


if __name__ == "__main__":
    sys.exit(main())
