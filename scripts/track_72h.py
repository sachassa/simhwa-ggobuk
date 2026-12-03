#!/usr/bin/env python3
"""
72-hour candidate view-count & acceleration tracker using PURE WEB CRAWLING
(Zero YouTube API quota, zero external dependencies).
Reads the latest report date from data/dates.json and updates data/crawl_tracking_history.json.
"""
import os
import json
import time
import datetime
import re
import urllib.request
import urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed

try:  # 실행 완료 시각(sync_status 하트비트) — 실패해도 추적은 계속한다
    from db_heartbeat import beat
except Exception:  # pragma: no cover
    def beat(*args, **kwargs):
        return False

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATES_FILE = os.path.join(REPO_ROOT, "data", "dates.json")
TRACK_FILE = os.path.join(REPO_ROOT, "data", "crawl_tracking_history.json")


def push_snapshots_to_supabase(snaps):
    sb_url = os.environ.get("SUPABASE_URL", "").rstrip("/")
    sb_key = os.environ.get("SUPABASE_SECRET_KEY", "")
    if not (sb_url and sb_key and snaps):
        return
    for i in range(0, len(snaps), 200):
        chunk = snaps[i : i + 200]
        req = urllib.request.Request(
            f"{sb_url}/rest/v1/crawl_snapshots",
            data=json.dumps(chunk, ensure_ascii=False).encode("utf-8"),
            method="POST",
            headers={
                "apikey": sb_key,
                "Authorization": f"Bearer {sb_key}",
                "Content-Type": "application/json",
                "Prefer": "return=minimal",
            },
        )
        try:
            urllib.request.urlopen(req, timeout=15).read()
        except Exception as e:
            print("Supabase snapshot push error:", e)


def get_latest_data_file():
    if not os.path.exists(DATES_FILE):
        return None
    try:
        with open(DATES_FILE, encoding="utf-8") as f:
            dates = json.load(f)
        if dates and isinstance(dates, list):
            latest = dates[0].get("date")
            if latest:
                path = os.path.join(REPO_ROOT, "data", f"{latest}.json")
                if os.path.exists(path):
                    return path
    except Exception as e:
        print("Error reading dates.json:", e)
    return None


def is_stalled(recs):
    """Drop videos whose hourly view growth (VPH) has flattened or collapsed."""
    if not recs or len(recs) < 3:
        return False
    r1, r2, r3 = recs[-3], recs[-2], recs[-1]
    dt1 = max((r2["ts"] - r1["ts"]) / 3600.0, 0.1)
    dt2 = max((r3["ts"] - r2["ts"]) / 3600.0, 0.1)
    vph1 = (r2["views"] - r1["views"]) / dt1
    vph2 = (r3["views"] - r2["views"]) / dt2
    if vph2 <= 10:
        return True
    if vph1 > 0 and vph2 < vph1 * 0.35 and vph2 < 100:
        return True
    return False


def get_candidates(history=None, now_ts=None):
    vids = []
    seen = set()
    history = history or {}
    now_ts = now_ts or int(time.time())
    cutoff_72h = now_ts - 72 * 3600
    skipped_72h = 0
    skipped_stalled = 0
    data_file = get_latest_data_file()
    if not data_file:
        return vids
    try:
        with open(data_file, encoding="utf-8") as f:
            d = json.load(f)
        up_map = {}
        for c in d.get("cards", []):
            if c.get("vid") and c.get("uploaded"):
                up_map[c["vid"]] = c["uploaded"]

        def consider(vid, uploaded_str=None):
            nonlocal skipped_72h, skipped_stalled
            if not vid or vid in seen:
                return
            seen.add(vid)
            up = uploaded_str or up_map.get(vid)
            if up and re.match(r"^\d{4}-\d{2}-\d{2}", up):
                try:
                    dt = datetime.datetime.strptime(up[:10], "%Y-%m-%d").replace(tzinfo=datetime.timezone.utc)
                    if dt.timestamp() < cutoff_72h - 24 * 3600:
                        skipped_72h += 1
                        return
                except Exception:
                    pass
            if is_stalled(history.get(vid)):
                skipped_stalled += 1
                return
            vids.append(vid)

        for key in ("vph_groups", "monster_groups", "new_groups"):
            for g in d.get(key, []):
                html = g.get("html", "")
                for m in re.finditer(r'class="thumb"[^>]*href="https://www\.youtube\.com/watch\?v=([A-Za-z0-9_-]{11})', html):
                    consider(m.group(1))
                for c in g.get("cards", []):
                    consider(c.get("vid"), c.get("uploaded"))
        for c in d.get("cards", []):
            if c.get("new"):
                consider(c.get("vid"), c.get("uploaded"))
        print(f"Candidates: {len(vids)} active (skipped >72h: {skipped_72h}, stalled: {skipped_stalled})")
    except Exception as e:
        print("Error loading latest data file:", e)
    return vids[:120]


def fetch_views_crawling(vid):
    url = f"https://www.youtube.com/watch?v={vid}"
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
            "Accept-Language": "ko-KR,ko;q=0.9,en-US;q=0.8,en;q=0.7",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=8) as res:
            html = res.read().decode("utf-8", "ignore")
            m = re.search(r'"views":\{"simpleText":"[^\d]*([0-9,]+)[^"]*"', html)
            if m:
                return vid, int(m.group(1).replace(",", ""))
            m2 = re.search(r'"viewCount":"(\d+)"', html)
            if m2:
                return vid, int(m2.group(1))
    except Exception:
        pass
    return vid, None


def run():
    now_ts = int(time.time())
    now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()

    history = {}
    if os.path.exists(TRACK_FILE):
        try:
            with open(TRACK_FILE, encoding="utf-8") as f:
                history = json.load(f)
        except Exception:
            history = {}

    vids = get_candidates(history, now_ts)
    if not vids:
        print("No active candidates found to track.")
        beat("track_72h", detail={"tracked": 0, "candidates": 0})
        return

    success_count = 0
    new_snaps = []
    with ThreadPoolExecutor(max_workers=8) as pool:
        futures = [pool.submit(fetch_views_crawling, vid) for vid in vids]
        for fut in as_completed(futures):
            vid, views = fut.result()
            if views is not None:
                recs = history.get(vid, [])
                snap = {"ts": now_ts, "iso": now_iso, "views": views}
                recs.append(snap)
                new_snaps.append({"vid": vid, "views": views, "ts": now_ts, "iso": now_iso})
                # Keep records within 72h
                history[vid] = [r for r in recs if now_ts - r["ts"] <= 72 * 3600]
                success_count += 1

    push_snapshots_to_supabase(new_snaps)

    # Prune stale videos that haven't been updated in > 72h
    history = {
        k: v for k, v in history.items() if v and (now_ts - v[-1]["ts"] <= 72 * 3600)
    }

    os.makedirs(os.path.dirname(TRACK_FILE), exist_ok=True)
    with open(TRACK_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=2)

    print(
        f"72h crawl tracking: {success_count}/{len(vids)} updated at {now_iso} (Quota used: 0)"
    )
    beat("track_72h", detail={"tracked": success_count, "candidates": len(vids)})


if __name__ == "__main__":
    run()
