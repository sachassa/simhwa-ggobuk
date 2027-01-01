#!/usr/bin/env python3
"""
YouTube API 사전 수집 (2시간 주기 · API 쿼터 로테이션)

심화꼬북 파이프라인의 [기계] 파트. 크롤링만으로 후보를 모으면 발굴이 느리므로,
2시간마다 YouTube Data API를 미리 써서 (1) 새 후보를 직접 발굴하고
(2) 크롤러가 모아 둔 후보의 실측 메타데이터를 미리 채워 둔다.

쿼터 설계 (2026-12-04 실측 기준)
  · 메인 풀: 키 2개 × 10,000유닛 = 하루 20,000유닛, 태평양시간 자정 리셋.
    videos.list·channels.list 는 50개 묶음당 1유닛이다(회당 8~30유닛).
  · search.list 는 프로젝트(=키)당 **별도 'Search Queries per day' 버킷(기본 100회)**을 쓴다.
    버킷이 차면 HTTP 429 rateLimitExceeded + "Quota exceeded for quota metric 'Search Queries'" 가 온다.
  · 2시간 사전 수집: 하루 최대 14,400유닛 (회당 search.list 최대 12회 = 1,200유닛
    + videos.list/channels.list 약 15~30유닛)
  · 아침·저녁 통합 보고용 여분: 약 5,600유닛 (+ 남은 search 버킷).
  · 키 2개는 사용량이 적은 쪽부터 번갈아 써서 한쪽이 먼저 마르지 않게 한다.
  · 하루 상한(14,400)에 가까워지면 그 회차 search.list 횟수를 자동으로 줄인다.
  · search 버킷이 소진되면 search 단계만 건너뛰고 crawled_pool 실측(videos/channels)은 계속한다.

회차 동작
  1. config/youtube_api_keys.json·config/supabase.json 로드
  2. crawl_pool.py의 SEED_QUERIES(22분야 × 국내 3 + 해외 3 = 132시드)에서
     국내 6 + 해외 6을 커서(data/.api_cursor.json)로 돌려 가며 search.list
     (최근 30일 publishedAfter, maxResults=50, viewCount/relevance 혼합)
  3. data/crawled_pool.json의 최신 미검증 후보 + 2에서 발굴한 영상을
     videos.list / channels.list로 일괄 실측 (API 원본 전량 보관)
  4. 가입 1년 이내 · 방송사/언론사 키워드 제외 후보를 Supabase
     videos / channels / crawled_pool 에 적재

사용
  python3 scripts/api_precollect.py                 # 정상 1회
  python3 scripts/api_precollect.py --max-searches 1  # 쿼터 적게 쓰는 점검
  python3 scripts/api_precollect.py --dry-run       # API는 호출, DB는 쓰지 않음
"""
import argparse
import datetime
import gzip
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

try:  # 실행 완료 시각(sync_status 하트비트) — 실패해도 수집은 계속한다
    from db_heartbeat import beat
except Exception:  # pragma: no cover
    def beat(*args, **kwargs):
        return False

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_DIR = os.path.abspath(os.path.join(REPO_ROOT, "..", "..", "config"))
KEYS_FILE = os.path.join(CONFIG_DIR, "youtube_api_keys.json")
SUPA_FILE = os.path.join(CONFIG_DIR, "supabase.json")
POOL_FILE = os.path.join(REPO_ROOT, "data", "crawled_pool.json")
CURSOR_FILE = os.path.join(REPO_ROOT, "data", ".api_cursor.json")
# 2026-12-21: Supabase videos 에서 지운 오래된 탈락(reject) 영상의 vid 만 남겨 둔 방지 목록.
# videos 테이블에 없어도 이 목록에 있으면 다시 실측·재분석하지 않는다(탈락 사유가 같으므로).
REJECTED_BLOCK_FILE = os.path.join(REPO_ROOT, "data", "rejected_vids.json")

API_ROOT = "https://www.googleapis.com/youtube/v3"
KST = datetime.timezone(datetime.timedelta(hours=9))

# ---- 쿼터 배분 ----------------------------------------------------------
DAILY_PRECOLLECT_BUDGET = 14_400   # 2시간 사전 수집 몫 (나머지 ~5,600은 통합 보고)
MAX_SEARCH_CALLS_PER_RUN = 8       # 회당 search.list 상한 (800유닛, 하루 96회 — 보고용 104회 여유)
SEARCH_COST = 100
# search.list는 프로젝트(키)당 별도 'Search Queries per day' 버킷이 있다.
# 2026-12-04 실측: 버킷이 차면 HTTP 429 rateLimitExceeded + "Quota exceeded for quota metric 'Search Queries'"가 온다.
SEARCH_CALLS_PER_KEY_PER_DAY = 100
MAX_VERIFY_IDS = 500               # 회당 videos.list 실측 상한 (videos 10 + channels 10 ≈ 20유닛)
POOL_CANDIDATES_PER_RUN = 200      # crawled_pool에서 끌어올 미검증 후보 수
PUBLISHED_AFTER_DAYS = 30
MAX_CHANNEL_AGE_DAYS = 365         # 가입 1년 이내만 저장 (전 탭 공통 규칙)
NEW_CHANNEL_DAYS = 90              # 신생채널 배지 (3개월)
UNICORN_CHANNEL_DAYS = 30          # 괴물신생 가입 조건
UNICORN_MAX_VIDEOS = 5
UNICORN_MAX_SUBS = 1_000

# 1차 제외: 방송사·언론사·공공기관·공식 미디어 (개인 크리에이터가 아니면 제외)
# 2026-12-04: 채널명에만 건다(제목에 걸면 'documentary'·'다큐' 시드로 찾은 개인 영상까지 버렸다 — 후보 5,000편 중 205편).
#   영문 약자는 앞뒤가 영문자가 아닐 때만(NOOBS·OBSESSED 같은 낱말에 걸리지 않게). 한글 붙은 'SBS뉴스'는 그대로 걸린다.
_ABBR = r"SBS|KBS|MBC|JTBC|YTN|MBN|EBS|KTV|OBS|BBC|CNN|NHK"
BROADCASTER_RE = re.compile(
    r"((?<![A-Za-z])(" + _ABBR + r")(?![A-Za-z])|TV조선|채널A|연합뉴스|뉴시스|뉴스1|서울신문|조선일보|중앙일보|"
    r"한겨레|경향신문|한국경제|매일경제|머니투데이|이데일리|국회방송|"
    r"CNA Insider|Al Jazeera|Reuters|Associated Press|ABC News|NBC News|CBS News|DW News|Bloomberg|Forbes|The New York Times|The Guardian|France 24|Sky News|"
    r"뉴스|\bNews\b|다큐|\bDocumentary\b)",
    re.IGNORECASE,
)


# ---- 공통 유틸 ----------------------------------------------------------
def now_kst():
    return datetime.datetime.now(KST)


def iso_utc(dt):
    return dt.astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_duration(text):
    """ISO 8601 duration (PT1H2M3S) → 초"""
    m = re.match(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", text or "")
    if not m:
        return 0
    d, h, mi, s = (int(x) if x else 0 for x in m.groups())
    return d * 86400 + h * 3600 + mi * 60 + s


def quota_day():
    """쿼터 리셋 기준일(태평양시간). tzdata가 없으면 UTC-8로 계산."""
    try:
        from zoneinfo import ZoneInfo
        return datetime.datetime.now(ZoneInfo("America/Los_Angeles")).strftime("%Y-%m-%d")
    except Exception:
        pt = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=8)
        return pt.strftime("%Y-%m-%d")


def load_json(path, default=None):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def save_json(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp, path)


# ---- YouTube API --------------------------------------------------------
class QuotaExhausted(Exception):
    """메인 쿼터(키당 10,000유닛/일) 소진."""
    pass


class SearchQuotaExhausted(Exception):
    """search.list 전용 버킷(프로젝트=키당 100회/일) 소진. 메인 쿼터와 별개다."""
    pass


class ApiClient:
    def __init__(self, keys, cursor):
        self.keys = keys
        self.cursor = cursor
        self.units = 0

    def _pick_key(self, bucket="main"):
        usage = self.cursor.setdefault("units_by_key", {})
        if bucket == "search":
            # search 버킷은 메인 쿼터와 별개라, 메인만 마른 키도 search는 계속 쓸 수 있다.
            dead = set(self.cursor.setdefault("search_exhausted_keys", []))
            calls = self.cursor.setdefault("searches_by_key", {})
            alive = [i for i in range(len(self.keys))
                     if str(i) not in dead and calls.get(str(i), 0) < SEARCH_CALLS_PER_KEY_PER_DAY]
            if not alive:
                raise SearchQuotaExhausted(
                    f"모든 키의 search.list 버킷(키당 {SEARCH_CALLS_PER_KEY_PER_DAY}회/일) 소진")
            alive.sort(key=lambda i: (calls.get(str(i), 0), usage.get(str(i), 0)))
            return alive[0]
        dead = set(self.cursor.setdefault("exhausted_keys", []))
        alive = [i for i in range(len(self.keys)) if str(i) not in dead]
        if not alive:
            raise QuotaExhausted("모든 API 키가 오늘 한도 소진으로 표시됨")
        alive.sort(key=lambda i: usage.get(str(i), 0))
        return alive[0]

    def call(self, endpoint, params, cost, bucket="main"):
        last_err = None
        quota_hit = False
        for _ in range(len(self.keys)):
            idx = self._pick_key(bucket)
            query = dict(params)
            query["key"] = self.keys[idx]
            url = f"{API_ROOT}/{endpoint}?" + urllib.parse.urlencode(query, safe=",|")
            try:
                req = urllib.request.Request(url, headers={"Accept-Encoding": "gzip"})
                with urllib.request.urlopen(req, timeout=20) as res:
                    raw = res.read()
                    if "gzip" in (res.headers.get("Content-Encoding") or "").lower():
                        raw = gzip.decompress(raw)
                    data = json.loads(raw.decode("utf-8"))
                self._add_usage(idx, cost, bucket)
                return data
            except urllib.error.HTTPError as e:
                body = ""
                try:
                    body = e.read().decode("utf-8", "ignore")
                except Exception:
                    pass
                last_err = f"HTTP {e.code} {body[:200]}"
                # ① search.list 전용 버킷 소진 (HTTP 429 rateLimitExceeded + 'Search Queries')
                if e.code in (403, 429) and ("Search Queries" in body or "search queries" in body.lower()):
                    quota_hit = True
                    dead = self.cursor.setdefault("search_exhausted_keys", [])
                    if str(idx) not in dead:
                        dead.append(str(idx))
                    continue
                # ② 메인 쿼터(10,000유닛) 소진
                if e.code in (403, 429) and ("quotaExceeded" in body or "dailyLimitExceeded" in body):
                    quota_hit = True
                    dead = self.cursor.setdefault("exhausted_keys", [])
                    if str(idx) not in dead:
                        dead.append(str(idx))
                    continue
                if e.code in (400, 404):
                    raise RuntimeError(last_err)
                time.sleep(0.4)
                continue
            except Exception as e:  # 네트워크
                last_err = str(e)
                continue
        if quota_hit:
            if bucket == "search":
                raise SearchQuotaExhausted(f"search.list 버킷 소진: {last_err}")
            raise QuotaExhausted(f"메인 쿼터 소진: {last_err}")
        raise RuntimeError(f"API 호출 실패: {last_err}")

    def _add_usage(self, idx, cost, bucket="main"):
        usage = self.cursor.setdefault("units_by_key", {})
        usage[str(idx)] = usage.get(str(idx), 0) + cost
        self.cursor["units_today"] = self.cursor.get("units_today", 0) + cost
        self.units += cost
        if bucket == "search":
            calls = self.cursor.setdefault("searches_by_key", {})
            calls[str(idx)] = calls.get(str(idx), 0) + 1
            self.cursor["searches_today"] = self.cursor.get("searches_today", 0) + 1


# ---- Supabase -----------------------------------------------------------
class Supa:
    def __init__(self, url, key):
        self.url = url.rstrip("/")
        self.key = key

    def _req(self, path, method="GET", body=None, prefer=None, timeout=30):
        headers = {
            "apikey": self.key,
            "Authorization": f"Bearer {self.key}",
            "Content-Type": "application/json",
            "Accept-Encoding": "gzip",
        }
        if prefer:
            headers["Prefer"] = prefer
        data = json.dumps(body, ensure_ascii=False).encode("utf-8") if body is not None else None
        req = urllib.request.Request(self.url + "/rest/v1/" + path, data=data, method=method, headers=headers)
        with urllib.request.urlopen(req, timeout=timeout) as res:
            raw = res.read()
            if "gzip" in (res.headers.get("Content-Encoding") or "").lower():
                raw = gzip.decompress(raw)
        return json.loads(raw) if raw else None

    def count_rows(self, table, col="*"):
        """테이블 전체 행 수 (PostgREST count=exact). 실패하면 None."""
        headers = {
            "apikey": self.key,
            "Authorization": f"Bearer {self.key}",
            "Prefer": "count=exact",
            "Range": "0-0",
            "Accept-Encoding": "gzip",
        }
        req = urllib.request.Request(f"{self.url}/rest/v1/{table}?select={col}", headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=30) as res:
                content_range = res.headers.get("Content-Range") or ""
        except Exception as e:
            print(f"[warn] {table} 행 수 조회 실패: {e}", file=sys.stderr)
            return None
        total = content_range.split("/")[-1]
        return int(total) if total.isdigit() else None

    def existing_vids(self, vids):
        found = set()
        for i in range(0, len(vids), 120):
            chunk = vids[i:i + 120]
            q = "videos?select=vid&vid=in.(" + ",".join(chunk) + ")"
            try:
                rows = self._req(q)
                for r in rows or []:
                    found.add(r["vid"])
            except Exception as e:
                print(f"[warn] videos 조회 실패: {e}", file=sys.stderr)
        return found

    def upsert(self, table, rows, on_conflict, ignore=True):
        if not rows:
            return 0
        prefer = "resolution=ignore-duplicates,return=minimal" if ignore else "resolution=merge-duplicates,return=minimal"
        done = 0
        for i in range(0, len(rows), 200):
            chunk = rows[i:i + 200]
            try:
                self._req(f"{table}?on_conflict={on_conflict}", method="POST", body=chunk, prefer=prefer)
                done += len(chunk)
            except urllib.error.HTTPError as e:
                body = ""
                try:
                    body = e.read().decode("utf-8", "ignore")
                except Exception:
                    pass
                print(f"[warn] {table} upsert 실패 {e.code}: {body[:300]}", file=sys.stderr)
            except Exception as e:
                print(f"[warn] {table} upsert 실패: {e}", file=sys.stderr)
        return done


# ---- 시드 로테이션 ------------------------------------------------------
def load_seeds():
    scripts_dir = os.path.dirname(os.path.abspath(__file__))
    if scripts_dir not in sys.path:
        sys.path.insert(0, scripts_dir)
    try:
        import crawl_pool  # noqa: E402
        seeds = list(crawl_pool.SEED_QUERIES)
    except Exception as e:
        print(f"[warn] crawl_pool 시드 로드 실패({e}) — 내장 기본 시드 사용", file=sys.stderr)
        seeds = [
            ("해외 반응·국뽕", "해외반응 한국"), ("해외 반응·국뽕", "foreigner reaction Korea"),
            ("괴담·공포·실화", "무서운 이야기 실화"), ("괴담·공포·실화", "scary true stories"),
        ]
    kr = [s for s in seeds if re.search(r"[가-힣]", s[1])]
    en = [s for s in seeds if not re.search(r"[가-힣]", s[1])]
    return kr, en


def pick_rotation(kr, en, cursor, count):
    """국내 절반 + 해외 절반을 커서 위치에서 잘라 온다 (50:50)."""
    kr_n = count // 2
    en_n = count - kr_n
    picked = []
    for pool, n, track in ((kr, kr_n, "kr"), (en, en_n, "en")):
        if not pool:
            continue
        start = cursor % len(pool)
        for j in range(n):
            cat, query = pool[(start + j) % len(pool)]
            picked.append((cat, query, track))
    return picked


# ---- 메인 --------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-searches", type=int, default=MAX_SEARCH_CALLS_PER_RUN)
    ap.add_argument("--dry-run", action="store_true", help="API는 호출하되 DB에는 쓰지 않음")
    args = ap.parse_args()

    started = now_kst()
    keys_cfg = load_json(KEYS_FILE, {})
    keys = keys_cfg.get("keys") or []
    supa_cfg = load_json(SUPA_FILE, {})
    if not keys:
        print("config/youtube_api_keys.json 에 키가 없습니다.", file=sys.stderr)
        return 2

    # 커서: 하루(태평양일)가 바뀌면 사용량 초기화
    cursor = load_json(CURSOR_FILE, {}) or {}
    today = quota_day()
    if cursor.get("quota_day") != today:
        cursor = {"quota_day": today, "search_cursor": 0, "units_by_key": {}, "units_today": 0,
                  "runs_today": 0, "exhausted_keys": [], "search_exhausted_keys": [],
                  "searches_by_key": {}, "searches_today": 0}
    cursor.setdefault("search_cursor", 0)
    cursor.setdefault("units_today", 0)
    cursor.setdefault("runs_today", 0)
    cursor.setdefault("searches_by_key", {})
    cursor.setdefault("searches_today", 0)
    cursor.setdefault("search_exhausted_keys", [])

    remaining_budget = DAILY_PRECOLLECT_BUDGET - cursor["units_today"] - 35  # 실측 메타 여유
    searches_allowed = max(0, min(args.max_searches, MAX_SEARCH_CALLS_PER_RUN, remaining_budget // SEARCH_COST))
    if searches_allowed <= 0 and remaining_budget < SEARCH_COST:
        print(f"오늘 사전 수집 한도({DAILY_PRECOLLECT_BUDGET}유닛)에 도달 — 이번 회차는 건너뜁니다. "
              f"(사용 {cursor['units_today']}유닛)")
        save_json(CURSOR_FILE, cursor)
        return 0

    client = ApiClient(keys, cursor)
    kr_seeds, en_seeds = load_seeds()
    rotation = pick_rotation(kr_seeds, en_seeds, cursor["search_cursor"], searches_allowed)
    cursor["search_cursor"] = cursor["search_cursor"] + len(rotation)

    published_after = iso_utc(started - datetime.timedelta(days=PUBLISHED_AFTER_DAYS))
    discovered = {}   # vid -> {cat, query, track, title, channel_name, channel_id}
    search_calls = 0
    for i, (cat, query, track) in enumerate(rotation):
        order = "viewCount" if i % 2 == 0 else "relevance"
        params = {
            "part": "snippet",
            "type": "video",
            "q": query,
            "maxResults": 50,
            "order": order,
            "publishedAfter": published_after,
            "relevanceLanguage": "ko" if track == "kr" else "en",
        }
        try:
            data = client.call("search", params, SEARCH_COST, bucket="search")
            search_calls += 1
        except (SearchQuotaExhausted, QuotaExhausted) as e:
            print(f"[warn] search 중단 — {e}", file=sys.stderr)
            break
        except Exception as e:
            print(f"[warn] search 실패({query}): {e}", file=sys.stderr)
            continue
        for it in data.get("items", []):
            vid = (it.get("id") or {}).get("videoId")
            sn = it.get("snippet") or {}
            if not vid or vid in discovered:
                continue
            discovered[vid] = {
                "cat": cat, "query": query, "track": track,
                "title": sn.get("title", ""),
                "channel_name": sn.get("channelTitle", ""),
                "channel_id": sn.get("channelId", ""),
            }
        time.sleep(0.15)

    # 후보 풀: 검색 발굴 + crawled_pool 최신 미검증
    pool_items = (load_json(POOL_FILE, {}) or {}).get("items", [])
    pool_items = sorted(pool_items, key=lambda x: x.get("crawled_at", ""), reverse=True)
    pool_candidates = []
    for it in pool_items:
        vid = it.get("vid")
        if not vid or vid in discovered:
            continue
        if BROADCASTER_RE.search(it.get("channel_name") or ""):
            continue
        pool_candidates.append(it)
        if len(pool_candidates) >= POOL_CANDIDATES_PER_RUN:
            break

    supa = None
    if supa_cfg.get("url") and (supa_cfg.get("secret_key") or supa_cfg.get("service_key")):
        supa = Supa(supa_cfg["url"], supa_cfg.get("secret_key") or supa_cfg.get("service_key"))
    else:
        print("[warn] config/supabase.json 이 없어 DB에는 쓰지 않습니다(실측만).", file=sys.stderr)

    candidates = []
    for vid, meta in discovered.items():
        if BROADCASTER_RE.search(meta["channel_name"] or ""):
            continue
        candidates.append(dict(vid=vid, **meta))
    for it in pool_candidates:
        candidates.append({
            "vid": it["vid"], "cat": it.get("cat", ""), "query": it.get("query", ""),
            "track": "kr" if re.search(r"[가-힣]", it.get("query", "")) else "en",
            "title": it.get("title", ""), "channel_name": it.get("channel_name", ""),
            "channel_id": it.get("channel_id", ""),
        })

    # 이미 실측된 영상은 건너뛴다 (API 원본을 다시 사지 않는다)
    existing = supa.existing_vids([c["vid"] for c in candidates]) if supa else set()
    block = load_json(REJECTED_BLOCK_FILE, {}) or {}
    if isinstance(block, list):
        existing |= set(x for x in block if isinstance(x, str))
    else:
        existing |= set(x for x in (block.get("vids") or []) if isinstance(x, str))
    candidates = [c for c in candidates if c["vid"] not in existing][:MAX_VERIFY_IDS]

    # ---- videos.list 실측 ----
    videos = {}
    for i in range(0, len(candidates), 50):
        chunk = [c["vid"] for c in candidates[i:i + 50]]
        try:
            data = client.call("videos", {
                "part": "snippet,contentDetails,statistics,topicDetails,status",
                "id": ",".join(chunk),
                "maxResults": 50,
            }, 1)
        except Exception as e:
            print(f"[warn] videos.list 실패: {e}", file=sys.stderr)
            continue
        for it in data.get("items", []):
            videos[it["id"]] = it

    # ---- channels.list 실측 ----
    channel_ids = sorted({v["snippet"]["channelId"] for v in videos.values() if v.get("snippet")})
    channels = {}
    for i in range(0, len(channel_ids), 50):
        chunk = channel_ids[i:i + 50]
        try:
            data = client.call("channels", {
                "part": "snippet,statistics,contentDetails",
                "id": ",".join(chunk),
                "maxResults": 50,
            }, 1)
        except Exception as e:
            print(f"[warn] channels.list 실패: {e}", file=sys.stderr)
            continue
        for it in data.get("items", []):
            channels[it["id"]] = it

    # ---- 저장 행 구성 ----
    def channel_age_days(ch):
        pub = (ch.get("snippet") or {}).get("publishedAt")
        if not pub:
            return None
        try:
            dt = datetime.datetime.fromisoformat(pub.replace("Z", "+00:00"))
        except Exception:
            return None
        return (started - dt).days

    channel_rows = []
    for cid, ch in channels.items():
        sn = ch.get("snippet") or {}
        st = ch.get("statistics") or {}
        subs = int(st.get("subscriberCount") or 0)
        vcount = int(st.get("videoCount") or 0)
        age = channel_age_days(ch)
        channel_rows.append({
            "channel_id": cid,
            "name": sn.get("title", ""),
            "subscribers": subs,
            "video_count": vcount,
            "published_at": sn.get("publishedAt") or None,
            "is_new": bool(age is not None and age <= NEW_CHANNEL_DAYS),
            "is_unicorn": bool(age is not None and age <= UNICORN_CHANNEL_DAYS
                               and vcount < UNICORN_MAX_VIDEOS and subs <= UNICORN_MAX_SUBS),
            "updated_at": started.isoformat(timespec="seconds"),
        })

    video_rows = []
    skipped_old_channel = 0
    skipped_broadcaster = 0
    by_vid = {c["vid"]: c for c in candidates}
    for vid, v in videos.items():
        meta = by_vid.get(vid, {})
        sn = v.get("snippet") or {}
        st = v.get("statistics") or {}
        cid = sn.get("channelId", "")
        ch = channels.get(cid)
        age = channel_age_days(ch) if ch else None
        if BROADCASTER_RE.search(sn.get("channelTitle", "")):
            skipped_broadcaster += 1
            continue
        if age is None or age > MAX_CHANNEL_AGE_DAYS:
            skipped_old_channel += 1
            continue
        duration = parse_duration((v.get("contentDetails") or {}).get("duration", ""))
        ch_sn = (ch or {}).get("snippet") or {}
        video_rows.append({
            "vid": vid,
            "channel_id": cid,
            "cat": meta.get("cat", ""),
            "title": sn.get("title", ""),
            "form": "short" if 0 < duration <= 90 else "long",
            "track": meta.get("track", ""),
            "views": int(st.get("viewCount") or 0),
            "published_at": sn.get("publishedAt") or None,
            "is_new": bool(age <= NEW_CHANNEL_DAYS),
            "is_unicorn": bool((ch or {}).get("statistics") and age <= UNICORN_CHANNEL_DAYS
                               and int((ch.get("statistics") or {}).get("videoCount") or 0) < UNICORN_MAX_VIDEOS
                               and int((ch.get("statistics") or {}).get("subscriberCount") or 0) <= UNICORN_MAX_SUBS),
            "report_date": started.strftime("%Y-%m-%d"),
            "updated_at": started.isoformat(timespec="seconds"),
            "card_json": {
                "api": v,                     # videos.list 원본 (snippet.description·tags·categoryId·topicDetails 전량)
                "channel": ch,                # channels.list 원본
                "precollect": {
                    "collected_at": started.isoformat(timespec="seconds"),
                    "query": meta.get("query", ""),
                    "cat": meta.get("cat", ""),
                    "track": meta.get("track", ""),
                    "duration_sec": duration,
                    "channel_age_days": age,
                    "channel_title": ch_sn.get("title", sn.get("channelTitle", "")),
                },
            },
        })

    pool_rows = []
    for vid, meta in discovered.items():
        pool_rows.append({
            "vid": vid,
            "cat": meta["cat"],
            "query": meta["query"],
            "title": meta["title"],
            "channel_name": meta["channel_name"],
            "channel_id": meta["channel_id"],
            "views_est": int((videos.get(vid, {}).get("statistics") or {}).get("viewCount") or 0),
            "published_text": ((videos.get(vid, {}).get("snippet") or {}).get("publishedAt") or "")[:10],
            "length_text": "",
            "crawled_at": started.isoformat(timespec="seconds"),
        })

    written = {"videos": 0, "channels": 0, "crawled_pool": 0}
    counts_before = {}
    counts_after = {}
    if supa and not args.dry_run:
        for table, col in (("videos", "vid"), ("channels", "channel_id"), ("crawled_pool", "vid")):
            counts_before[table] = supa.count_rows(table, col)
        written["videos"] = supa.upsert("videos", video_rows, "vid", ignore=True)
        written["channels"] = supa.upsert("channels", channel_rows, "channel_id", ignore=False)
        written["crawled_pool"] = supa.upsert("crawled_pool", pool_rows, "vid", ignore=False)
        for table, col in (("videos", "vid"), ("channels", "channel_id"), ("crawled_pool", "vid")):
            counts_after[table] = supa.count_rows(table, col)

    # 실제 DB에 늘어난 행 수 (attempted = upsert 요청에 실어 보낸 행 수)
    inserted = {}
    for table in ("videos", "channels", "crawled_pool"):
        b, a = counts_before.get(table), counts_after.get(table)
        inserted[table] = (a - b) if (b is not None and a is not None) else None

    cursor["runs_today"] += 1
    cursor["last_run"] = started.isoformat(timespec="seconds")
    cursor["last_result"] = {
        "searches": search_calls,
        "searches_by_key": cursor.get("searches_by_key", {}),
        "search_exhausted_keys": cursor.get("search_exhausted_keys", []),
        "units_this_run": client.units,
        "units_today": cursor["units_today"],
        "discovered": len(discovered),
        "verified_videos": len(videos),
        "verified_channels": len(channels),
        "saved_videos": len(video_rows),
        "saved_channels": len(channel_rows),
        "skipped_old_channel": skipped_old_channel,
        "skipped_broadcaster": skipped_broadcaster,
        "written": written,
        "inserted": inserted,
        "table_rows_before": counts_before,
        "table_rows_after": counts_after,
        "dry_run": bool(args.dry_run),
    }
    save_json(CURSOR_FILE, cursor)

    print(json.dumps({
        "run_at": started.isoformat(timespec="seconds"),
        "quota_day": cursor["quota_day"],
        "search_calls": search_calls,
        "search_units": search_calls * SEARCH_COST,
        "searches_total_today": cursor.get("searches_today", 0),
        "searches_by_key": cursor.get("searches_by_key", {}),
        "search_exhausted_keys": cursor.get("search_exhausted_keys", []),
        "units_this_run": client.units,
        "units_today": cursor["units_today"],
        "daily_budget": DAILY_PRECOLLECT_BUDGET,
        "discovered": len(discovered),
        "candidates_after_existing_filter": len(candidates),
        "verified_videos": len(videos),
        "verified_channels": len(channels),
        "saved_videos": len(video_rows),
        "saved_channels": len(channel_rows),
        "skipped_old_channel": skipped_old_channel,
        "skipped_broadcaster": skipped_broadcaster,
        "written": written,
        "inserted": inserted,
        "table_rows_before": counts_before,
        "table_rows_after": counts_after,
        "dry_run": bool(args.dry_run),
    }, ensure_ascii=False, indent=2))

    if not args.dry_run:
        beat("api_precollect", detail={
            "searches": search_calls,
            "units": client.units,
            "discovered": len(discovered),
            "videos": len(video_rows),
            "channels": len(channel_rows),
            "inserted": inserted,
            "searches_total_today": cursor.get("searches_today", 0),
            "units_today": cursor.get("units_today", 0),
        })
    return 0


if __name__ == "__main__":
    sys.exit(main())
