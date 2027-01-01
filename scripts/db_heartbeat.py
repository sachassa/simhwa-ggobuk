#!/usr/bin/env python3
"""
스크립트 실행 완료 시각을 Supabase `sync_status` 에 남기는 하트비트.

화면(index.html)은 publishable 키로 `sync_status` 를 읽어 상단에
`🔄 DB 갱신 MM.DD HH:MM` (KST) 을 표시한다. 즉 이 테이블은
"파이썬이 마지막으로 DB를 갱신한 시각"을 사이트에 보여 주는 용도다.

규칙
- 스크립트 하나당 한 행(id = 스크립트명)을 upsert 하고, 끝난 시각만 덮어쓴다.
- 기록 실패가 본 작업을 실패시키지 않는다(경고만 stderr 로 남긴다).
- 접속 정보는 환경변수 SUPABASE_URL / SUPABASE_SECRET_KEY,
  없으면 작업 폴더의 config/supabase.json 을 쓴다(save_daily_rankings.py 와 동일).
- DB를 실제로 쓰지 않은 실행(--dry-run, --csv)은 기록하지 않는다.

사용
  from db_heartbeat import beat
  beat("crawl_pool", detail={"total": 5000, "new": 120})

  python3 scripts/db_heartbeat.py                                  # sync_status 현재 상태 출력
  python3 scripts/db_heartbeat.py crawl_pool --detail '{"n": 1}'   # 수동 점검 기록
"""
import datetime
import gzip
import json
import os
import sys
import urllib.error
import urllib.request

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_FILE = os.path.abspath(os.path.join(REPO_ROOT, "..", "..", "config", "supabase.json"))
TABLE = "sync_status"
TIMEOUT = 8

KST = datetime.timezone(datetime.timedelta(hours=9))


def sb_conf():
    url = os.environ.get("SUPABASE_URL", "").rstrip("/")
    key = os.environ.get("SUPABASE_SECRET_KEY", "")
    if url and key:
        return url, key
    if os.path.exists(CONFIG_FILE):
        try:
            cfg = json.load(open(CONFIG_FILE, encoding="utf-8"))
        except Exception:
            return "", ""
        url = (cfg.get("url") or "").rstrip("/")
        key = cfg.get("secret_key") or cfg.get("service_key") or ""
        if url and key:
            return url, key
    return "", ""


def beat(script, status="ok", detail=None, url=None, key=None):
    """sync_status 에 (script, 지금 시각, 상태, 상세) 를 upsert. 실패해도 예외를 던지지 않는다."""
    try:
        if not url or not key:
            url, key = sb_conf()
        if not (url and key):
            print("[heartbeat] supabase 설정이 없어 기록을 건너뜁니다.", file=sys.stderr)
            return False

        now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)
        row = {
            "id": script,
            "source": script,
            "last_updated_at": now.isoformat().replace("+00:00", "Z"),
            "detail": dict(detail or {}, status=status,
                           at_kst=now.astimezone(KST).strftime("%Y-%m-%d %H:%M:%S")),
        }
        req = urllib.request.Request(
            f"{url}/rest/v1/{TABLE}?on_conflict=id",
            data=json.dumps([row], ensure_ascii=False).encode("utf-8"),
            method="POST",
            headers={
                "apikey": key,
                "Authorization": f"Bearer {key}",
                "Content-Type": "application/json",
                "Prefer": "resolution=merge-duplicates,return=minimal",
            },
        )
        urllib.request.urlopen(req, timeout=TIMEOUT).read()
        return True
    except Exception as e:
        print(f"[heartbeat] sync_status 기록 실패({script}): {e}", file=sys.stderr)
        return False


def show():
    url, key = sb_conf()
    if not (url and key):
        raise SystemExit("SUPABASE_URL / SUPABASE_SECRET_KEY 가 없다(config/supabase.json 확인).")
    req = urllib.request.Request(
        f"{url}/rest/v1/{TABLE}?select=id,source,last_updated_at,detail&order=last_updated_at.desc",
        headers={"apikey": key, "Authorization": f"Bearer {key}", "Accept-Encoding": "gzip"},
    )
    with urllib.request.urlopen(req, timeout=TIMEOUT) as res:
        raw = res.read()
        if "gzip" in (res.headers.get("Content-Encoding") or "").lower():
            raw = gzip.decompress(raw)
    rows = json.loads(raw.decode("utf-8"))
    if not rows:
        print(f"{TABLE}: (비어 있음)")
        return
    for r in rows:
        print(f"{r['last_updated_at']}  {r['id']:22s}  {json.dumps(r.get('detail'), ensure_ascii=False)}")


if __name__ == "__main__":
    argv = sys.argv[1:]
    if not argv:
        show()
    else:
        name = argv[0]
        status = "ok"
        detail = {}
        i = 1
        while i < len(argv):
            if argv[i] == "--status" and i + 1 < len(argv):
                status = argv[i + 1]
                i += 2
            elif argv[i] == "--detail" and i + 1 < len(argv):
                detail = json.loads(argv[i + 1])
                i += 2
            else:
                raise SystemExit(f"알 수 없는 인자: {argv[i]}")
        ok = beat(name, status=status, detail=detail)
        print("recorded" if ok else "failed")
        sys.exit(0 if ok else 1)
