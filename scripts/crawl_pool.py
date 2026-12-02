#!/usr/bin/env python3
"""
Unified YouTube candidate pool crawler (Zero YouTube API quota, zero external deps).
1. Fetches YouTube autocomplete suggestions for seed keywords.
2. Crawls YouTube search result pages (filtered to recent week/month) via ytInitialData.
3. Saves deduplicated fresh video & channel candidates to data/crawled_pool.json
   for instant API batch enrichment (videos.list + channels.list = 1 unit per 50 IDs).
"""
import os
import json
import time
import datetime
import re
import urllib.request
import urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POOL_FILE = os.path.join(REPO_ROOT, "data", "crawled_pool.json")

# Domestic & Global seed queries across core faceless categories
SEED_QUERIES = [
    ("해외 반응·국뽕", "해외반응 한국"),
    ("해외 반응·국뽕", "일본반응 한국"),
    ("해외 반응·국뽕", "foreigner reaction Korea"),
    ("해외 반응·국뽕", "why Korea"),
    ("사연", "사이다 사연 오디오북"),
    ("사연", "해외감동사연"),
    ("경제", "경제 위기 전망"),
    ("테크·AI·IT", "AI 충격 최신"),
    ("테크·AI·IT", "AI simulation experiment"),
    ("과학·우주", "우주 미스터리 과학"),
    ("역사", "한국사 숨겨진 이야기"),
    ("미스테리", "미제사건 미스테리"),
    ("범죄·법", "실제 사건 범죄"),
    ("건강·의학", "건강 의학 의사 경고"),
    ("운세", "사주 관상 운세"),
    ("중드(중국드라마쇼츠)", "중국드라마 쇼츠 요약"),
    ("K-컬처·연예·스포츠", "K-pop reaction foreigner"),
    ("생활·살림", "생활 꿀팁 살림"),
    ("여행", "first time in Korea travel"),
    ("기업·브랜드", "기업 망한 이유 브랜드"),
]

# sp=EgQIAxAB -> This week (이번 주), sp=EgQIBBAB -> This month (이번 달)
SP_THIS_WEEK = "EgQIAxAB"


def parse_view_count(text):
    if not text:
        return 0
    t = text.replace(",", "").strip()
    m = re.search(r"([\d.]+)\s*(억|만|천|K|M|B)?", t, re.IGNORECASE)
    if not m:
        return 0
    num = float(m.group(1))
    unit = (m.group(2) or "").upper()
    mult = {"억": 100_000_000, "만": 10_000, "천": 1_000, "K": 1_000, "M": 1_000_000, "B": 1_000_000_000}.get(unit, 1)
    return int(num * mult)


def crawl_search(cat, query):
    encoded = urllib.parse.quote(query)
    url = f"https://www.youtube.com/results?search_query={encoded}&sp={SP_THIS_WEEK}"
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
            "Accept-Language": "ko-KR,ko;q=0.9,en-US;q=0.8,en;q=0.7",
        },
    )
    items = []
    try:
        with urllib.request.urlopen(req, timeout=10) as res:
            html = res.read().decode("utf-8", "ignore")
        m = re.search(r"var ytInitialData = (\{.*?\});</script>", html)
        if not m:
            return items
        data = json.loads(m.group(1))
        sections = (
            data.get("contents", {})
            .get("twoColumnSearchResultsRenderer", {})
            .get("primaryContents", {})
            .get("sectionListRenderer", {})
            .get("contents", [])
        )
        for sec in sections:
            for item in sec.get("itemSectionRenderer", {}).get("contents", []):
                vr = item.get("videoRenderer")
                if not vr:
                    continue
                vid = vr.get("videoId")
                if not vid:
                    continue
                title = "".join(r.get("text", "") for r in vr.get("title", {}).get("runs", []))
                ch_runs = vr.get("ownerText", {}).get("runs", [])
                ch_name = ch_runs[0].get("text", "") if ch_runs else ""
                ch_id = (
                    ch_runs[0]
                    .get("navigationEndpoint", {})
                    .get("browseEndpoint", {})
                    .get("browseId", "")
                    if ch_runs
                    else ""
                )
                view_text = vr.get("viewCountText", {}).get("simpleText", "") or "".join(
                    r.get("text", "") for r in vr.get("viewCountText", {}).get("runs", [])
                )
                pub_text = vr.get("publishedTimeText", {}).get("simpleText", "")
                len_text = vr.get("lengthText", {}).get("simpleText", "")
                items.append(
                    {
                        "vid": vid,
                        "cat": cat,
                        "query": query,
                        "title": title,
                        "channel_name": ch_name,
                        "channel_id": ch_id,
                        "view_text": view_text,
                        "views_est": parse_view_count(view_text),
                        "published_text": pub_text,
                        "length_text": len_text,
                    }
                )
    except Exception:
        pass
    return items


def run():
    now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()
    all_items = {}

    # Preserve existing items from last 48h if any, then merge new ones
    if os.path.exists(POOL_FILE):
        try:
            with open(POOL_FILE, encoding="utf-8") as f:
                old = json.load(f)
            for it in old.get("items", []):
                if it.get("vid"):
                    all_items[it["vid"]] = it
        except Exception:
            pass

    new_count = 0
    with ThreadPoolExecutor(max_workers=6) as pool:
        futures = [pool.submit(crawl_search, cat, q) for cat, q in SEED_QUERIES]
        for fut in as_completed(futures):
            for it in fut.result():
                vid = it["vid"]
                if vid not in all_items:
                    new_count += 1
                it["crawled_at"] = now_iso
                all_items[vid] = it

    # Keep top 1,500 most recent/highest-view candidates
    sorted_items = sorted(
        all_items.values(),
        key=lambda x: (x.get("crawled_at", ""), x.get("views_est", 0)),
        reverse=True,
    )[:1500]

    os.makedirs(os.path.dirname(POOL_FILE), exist_ok=True)
    with open(POOL_FILE, "w", encoding="utf-8") as f:
        json.dump(
            {
                "updated_at": now_iso,
                "total": len(sorted_items),
                "new_this_run": new_count,
                "items": sorted_items,
            },
            f,
            ensure_ascii=False,
            indent=2,
        )

    sb_url = os.environ.get("SUPABASE_URL", "").rstrip("/")
    sb_key = os.environ.get("SUPABASE_SECRET_KEY", "")
    if sb_url and sb_key and sorted_items:
        rows = [
            {
                "vid": it["vid"],
                "cat": it.get("cat", ""),
                "query": it.get("query", ""),
                "title": it.get("title", ""),
                "channel_name": it.get("channel_name", ""),
                "channel_id": it.get("channel_id", ""),
                "views_est": int(it.get("views_est") or 0),
                "published_text": it.get("published_text", ""),
                "length_text": it.get("length_text", ""),
                "crawled_at": it.get("crawled_at", now_iso),
            }
            for it in sorted_items[:500]
            if it.get("vid")
        ]
        for i in range(0, len(rows), 200):
            chunk = rows[i : i + 200]
            req = urllib.request.Request(
                f"{sb_url}/rest/v1/crawled_pool?on_conflict=vid",
                data=json.dumps(chunk, ensure_ascii=False).encode("utf-8"),
                method="POST",
                headers={
                    "apikey": sb_key,
                    "Authorization": f"Bearer {sb_key}",
                    "Content-Type": "application/json",
                    "Prefer": "resolution=merge-duplicates,return=minimal",
                },
            )
            try:
                urllib.request.urlopen(req, timeout=15).read()
            except Exception as e:
                print("Supabase pool push error:", e)

    print(f"Pool crawl complete: {len(sorted_items)} total (+{new_count} new) at {now_iso} (Quota used: 0)")


if __name__ == "__main__":
    run()
