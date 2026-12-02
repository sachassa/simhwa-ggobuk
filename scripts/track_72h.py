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


def get_candidates():
    vids = []
    seen = set()
    data_file = get_latest_data_file()
    if not data_file:
        return vids
    try:
        with open(data_file, encoding="utf-8") as f:
            d = json.load(f)
        for key in ("vph_groups", "new_groups"):
            for g in d.get(key, []):
                for c in g.get("cards", []):
                    vid = c.get("vid")
                    if vid and vid not in seen:
                        seen.add(vid)
                        vids.append(vid)
        for c in d.get("cards", []):
            vid = c.get("vid")
            if c.get("new") and vid and vid not in seen:
                seen.add(vid)
                vids.append(vid)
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
    vids = get_candidates()
    if not vids:
        print("No candidates found to track.")
        return

    now_ts = int(time.time())
    now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()

    history = {}
    if os.path.exists(TRACK_FILE):
        try:
            with open(TRACK_FILE, encoding="utf-8") as f:
                history = json.load(f)
        except Exception:
            history = {}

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


if __name__ == "__main__":
    run()
