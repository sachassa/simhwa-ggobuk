# 심화꼬북(SIMHWA GGOBUK) 전체 인수인계 문서 — Claude Code용

> **이 문서 하나로 이 시스템을 그대로 운영할 수 있게** 2026-12-03 기준 실제 코드·데이터·운영 지침을 전부 읽고 교차 확인해 작성했다.
> 저장소: `https://github.com/sachassa/simhwa-ggobuk` (**Public**) · 라이브: `https://sachassa.github.io/simhwa-ggobuk/`
> 최종 갱신: 2026-12-03 (KST) · 대상: 유튜브 소재 수집·분석·배포 전체 파이프라인

---

## 0. 30초 요약

- **무엇**: 얼굴 없는(Faceless) 다채널 유튜버가 쓸 **전 분야 유튜브 소재 트렌드**를 매일 2회(06:10·18:10 KST) 실측 수집·분석해 **모바일 웹앱 `심화꼬북`** 으로 배포하는 시스템.
- **기계(쿼터 0)**: GitHub Actions가 2시간마다 유튜브를 크롤링해 후보 풀·72시간 조회수 추적을 Supabase와 `data/`에 쌓는다.
- **AI(분석)**: 후보를 YouTube Data API로 정밀 실측하고, **실제 영상 프레임을 눈으로 판독**해 얼굴·주제 불일치를 걸러낸 뒤, 카드 HTML과 분석(떡상 이유·제작 방식·댓글)을 만들어 `data/{날짜}.json` + Supabase `daily_reports.payload`에 넣고 푸시한다.
- **화면**: `index.html`은 고정 껍데기. 회차마다 바뀌는 것은 JSON뿐. Service Worker가 HTML·JSON은 network-first, 이미지는 cache-first.
- **절대 대전제**: ① 본인 얼굴이 나오는 영상 금지 ② 방송사·언론사·공공기관·공식 미디어 제외 ③ 숫자를 유추해서 만들지 않는다 ④ 화면에 `영상이지`/`videoeasyy` 단어 금지 ⑤ Public 저장소에 비밀값 금지.

**지금 라이브 상태(2026-12-03 저녁 배포, 6탭)**: 추천 82 · 신생 97 · 급상승 25 · 괴물신생 12 · 대시보드 24 · 이슈 21분야. 탭 간 영상 중복 0, 채널 중복 0.

---

## 1. 프로젝트 개요와 대전제

### 1.1 무엇을 하는 시스템인가

| 구분 | 내용 |
|---|---|
| 사용자 | 다워니님 — 얼굴 없이 여러 유튜브 채널을 운영하는 크리에이터 |
| 목적 | 다음에 만들 영상의 **소재·각도·제목·첫 2초·썸네일·제작 방식**을 실측 데이터로 찾아 준다 |
| 1순위 분야 | 해외 반응(국뽕). 단, 전 분야를 매 회차 훑는다 |
| 결과물 | ① `심화꼬북` 웹앱(데이터만) ② 채팅 보고(총평·비교·한계) ③ 실측 근거 MD(로컬) |
| 보고 주기 | 매일 2회 — 06:10 시작(06:30 전후 전달), 18:10 시작. 정기 작업 정의: `scheduled-actions/📡-유튜브-소재-트렌드-통합-보고/action.md` |

### 1.2 대전제 — 이걸 어기면 결과물 전체가 무효다

1. **얼굴 없는 개인 크리에이터만**: 국내·해외 원본 모두, 유튜버 **본인 얼굴**이 카메라 앞에 나오는 브이로그·얼굴 토크·길거리 인터뷰·상담 진행은 추천에서 뺀다. 썸네일이 아니라 **본편 프레임**으로 판정한다(§4.7).
2. **방송사·언론사·공공기관·공식 미디어 전수 제외**: SBS·KBS·MBC·JTBC·YTN·연합뉴스·KTV·BBC·CNN·NHK WORLD·EBS 다큐·CNA Insider 등. **추천·신생·급상승·괴물신생은 물론, 카드 안의 `+ ⚠ 몰림 영상 N편` 목록에서도** 제외한다. 배급사·연예 기획사 채널도 개인 크리에이터가 아니면 제외.
3. **숫자를 유추해서 만들지 않는다**: 모든 판정선은 ① 다워니님이 정한 숫자 ② 벤치마크 사이트가 공개한 원문 ③ 우리가 실측한 값 중 하나여야 한다. "3배가 좋다더라" 같은 외부 블로그·일반론으로 조건을 만들지 않는다. 새 기준이 필요하면 **만들지 말고 다워니님께 묻는다**.
4. **얼굴 없는 채널의 전 분야**: 특정 분야만 골라 하지 않는다. 조사 단계는 제한 없이 끝까지 돌리고, 수록만 카테고리당 최대 30편.
5. **화면·보고 역할 분리**: 총평·비교 해설·한계는 **채팅**으로, HTML에는 **수집·분석된 데이터만** 남긴다.

### 1.3 표기 규칙 (화면 = 사용자 눈에 보이는 것)

| 항목 | 규칙 |
|---|---|
| 서비스명 | `심화꼬북` (상단 로고 `assets/simhwa-header-logo.png`, 원형 `assets/channel82-logo.png`) |
| 금지 단어 | 화면·배지·문구에 `영상이지`, `videoeasyy` **절대 노출 금지**. 비교 기능과 기준은 유지하되 브랜드만 숨긴다 |
| 숫자 단위 | 모든 조회수·구독자·평소 조회수를 `8.5천`, `44.8만`, `1.2억`처럼 **천/만/억**으로 통일. 원단위(`245,453`) 노출 금지 |
| 모바일 | 카드 **1열**, 항목별 **줄바꿈**(`·`로 한 줄 연결 금지), 필터는 `flex-wrap`, 탭은 390px에서 3×2줄, 제목·수치는 **가운데 정렬**이 기본 |
| 서술형 | 화면에 긴 설명문(`.secd`)·큰 KPI 박스 넣지 않는다. 탭을 누르면 바로 필터와 카드가 보여야 한다 |
| 날짜 | 카드에 `구독 OOO · 가입 YY.MM.DD · 업로드 YY.MM.DD` 표시. `개설 MM/DD` 회색 배지는 **넣지 않는다** |
| 중복 태그 | `.chline .tag`가 `.bgs .bg.topic`과 같으면 `.chline .tag`를 **출력하지 않는다** |
| 재생 | 썸네일 클릭 시 카드 안 iframe 즉시재생 + `▶ 유튜브에서 보기 ↗` 버튼. 탭·필터·검색·Esc로 화면이 바뀌면 **재생 중인 iframe을 모두 닫는다** |
| PC(821px+) | 다열 카드가 같은 행에서 **같은 높이로 stretch**되고, 수치 박스(`.stats3`)·토글 줄이 카드 바닥 쪽으로 **일자 정렬**된다. 모바일 1열은 자연 흐름 그대로 |

### 1.4 절대 하지 말 것

- Public 저장소에 API 키·Supabase `secret_key`/`service_role`·비밀번호 커밋.
- 실제 영상 프레임 판독을 생략하고 썸네일·제목만으로 수록.
- 출처 없는 숫자·조건 추가, 또는 다워니님이 정한 하한(1만/2만)을 임의로 완화.
- 카카오톡 등 **외부 메신저 자동 전송 연동** (지원하지 않으며, 하지 않기로 확정).
- `🃏 랭킹형` 탭을 말없이 다시 추가 (2026-12-03 저녁 사용자 지시로 제거, 현재 6탭).
- 영상이 여러 개 동시 재생되게 두기.

---

## 2. 전체 아키텍처 — 기계 vs AI 분리

### 2.1 두 파트

```
[기계 · GitHub Actions, 2시간마다, YouTube API 0유닛]
  scripts/track_72h.py     → 이미 아는 영상의 조회수를 웹 크롤링으로 재측정
  scripts/crawl_pool.py    → 자동완성 138시드 + 유튜브 검색(이번 주) 크롤링
        ↓
  data/crawl_tracking_history.json   (vid → [{ts, iso, views}] 72시간)
  data/crawled_pool.json             (vid, cat, query, title, channel, views_est …)
  Supabase crawl_snapshots / crawled_pool
        ↓
[기계 · Pickle 2시간 작업(`🔄 2시간 크롤러 실행 확인`), YouTube API 사용]
  scripts/api_precollect.py → search.list 로테이션 발굴 + 미검증 후보 videos/channels 실측
        ↓
  Supabase videos / channels / crawled_pool (API 원본 전량 card_json)
  data/.api_cursor.json              (로테이션 커서·쿼터 사용량, gitignore)
        ↓
[AI · 정기 보고 06:10 / 18:10]
  1) 후보 승계(전 회차 카드 + 크롤 풀) → 2) API 정밀 실측 → 3) 프레임 판독
  4) 카드 HTML·분석 생성 → 5) data/{날짜}.json + dates.json → 6) Supabase daily_reports
  7) git push → GitHub Pages → 8) 라이브 6탭·중복·모바일 검증 → 9) 채팅 보고
        ↓
[프론트 · 고정 껍데기]
  index.html + sw.js → Supabase daily_reports 먼저, 실패 시 data/{날짜}.json 폴백
```

### 2.2 실행 시간표

| 시각(KST) | 무엇 | 어디 |
|---|---|---|
| 2시간마다 `:17` (하루 12회) | 72시간 추적 + 후보 크롤링 | `.github/workflows/crawl-24h.yml` (`cron: "17 */2 * * *"`) |
| 2시간마다 | **API 사전 수집**(search.list 발굴 + 미검증 후보 실측) | 정기 작업 `🔄 2시간 크롤러 실행 확인` → `scripts/api_precollect.py` |
| 06:10 | 아침 통합 보고 | 정기 작업 `📡 유튜브 소재 트렌드 통합 보고` |
| 18:10 | 저녁 통합 보고 | 같은 작업 |
| (일시정지) | 3시간마다 조회수 추적 | `⏱️ 신생채널 24시간 조회수 추적` — 현재 `paused: true`. 추적은 위 Actions가 대신 수행 |

> 크론이 `:00`이면 GitHub 대기열에서 밀려 몇 시간씩 늦어졌다(2026-12-03 실측). 그래서 `:17`로 바꿨다. 워크플로는 **수동 실행(`workflow_dispatch`)도 가능**하다.
>
> **주의 — GitHub 스케줄은 자주 누락된다.** 2026-12-03 실측에서 하루 12회 중 2회(01:34Z·04:30Z)만 돌았고, 7시간 넘게 비는 구간이 있었다. 배포 전 `gh run list --workflow=crawl-24h.yml --limit 3`으로 최근 실행을 확인하고, 밀렸거나 비었으면 `gh workflow run crawl-24h.yml`로 즉시 1회 돌린 뒤 `gh run list`로 성공을 확인한다. 크롤러는 API 0유닛이라 수동 실행 비용이 없다.

### 2.3 저장소 구조 (2026-12-03 기준)

```
simhwa-ggobuk/
├─ HANDOVER.md                 ← 이 문서
├─ index.html                  고정 껍데기 (약 3,874줄 / 232KB) — 6탭·필터·카드·찜·로그인·가이드·수익검증 모달
├─ sw.js                       Service Worker (HTML/JSON network-first, 이미지 cache-first)
├─ manifest.json               PWA (standalone, #07080a, 256px 아이콘)
├─ promo.html                  소개용 프로모 페이지 (본 서비스 화면 아님)
├─ .nojekyll                   GitHub Pages Jekyll 비활성
├─ assets/                     로고·OG 썸네일·가이드 mp4·아키텍처 설명서 html
├─ data/
│   ├─ dates.json              [{date,label,count}] 최신순. 날짜 드롭다운·달력의 원본
│   ├─ {YYYY-MM-DD}.json       회차별 페이로드 (아래 §8.2 스키마)
│   ├─ crawled_pool.json       크롤러 후보 풀 (최대 5,000)
│   ├─ crawl_tracking_history.json  72시간 조회수 이력
│   └─ .api_cursor.json        API 사전 수집 로테이션·쿼터 커서 (gitignore, 로컬 전용)
├─ scripts/
│   ├─ crawl_pool.py           자동완성/검색 크롤러 (표준 라이브러리만, API 0유닛)
│   ├─ api_precollect.py       2시간마다 search.list 발굴 + videos/channels 실측 → Supabase
│   ├─ track_72h.py            72시간 추적 + VPH 꺾임 자동 제외
│   ├─ save_daily_rankings.py  회차 JSON → Supabase daily_rankings (날짜별·탭별 순위 + 전일 순위 변동)
│   ├─ db_heartbeat.py         스크립트 완료 시각을 Supabase sync_status 에 기록(화면 상단 `🔄 DB 갱신`)
│   ├─ sql/create_sync_status.sql      sync_status 생성 DDL(1회 실행용)
│   └─ sql/create_daily_rankings.sql   daily_rankings 생성 DDL(1회 실행용)
└─ .github/workflows/crawl-24h.yml
```

> `.build/`, `assets/og-thumb-v2~v4.png`는 현재 **미추적(untracked)** 상태다. 커밋에 섞지 말 것.

### 2.4 프론트엔드 로딩 순서 (중요)

0. `fetch(SB_URL + '/rest/v1/sync_status?select=id,last_updated_at&order=last_updated_at.desc&limit=20')` — publishable 키. 받은 최신 시각을 KST로 바꿔 상단 날짜줄 오른쪽 `🔄 DB 갱신 MM.DD HH:MM` 배지에 채운다(§8.6). 5분마다·탭 복귀 시 재조회하며, 실패하면 배지는 숨김으로 남는다.
1. `fetch(SB_URL + '/rest/v1/daily_reports?report_date=eq.{date}&select=payload')` — publishable 키, `cache:'no-store'`.
2. 실패하거나 payload가 비면 `fetch('data/{date}.json')` **폴백**.
3. `dates.json`도 Supabase `daily_reports?select=report_date,label,total_count&order=report_date.desc`를 먼저 시도하고, 실패 시 `data/dates.json`.
4. 날짜 드롭다운 기본값 = 목록의 첫 항목(최신=당일). `?d=YYYY-MM-DD`로 특정 회차 고정 가능.
5. 로딩은 최소 600ms 유지(로고 애니메이션), 실패 시 `.errbox`.

Supabase 접속 정보는 **`index.html` 안에 publishable 키로 인라인**되어 있다(`SB_URL`, `SB_KEY`). 이 값은 공개되어도 되는 키이며, **secret/service_role 키는 절대 `index.html`이나 저장소에 넣지 않는다**.

### 2.5 Service Worker `sw.js`

- `install` → `skipWaiting`, `activate` → 옛 캐시 삭제 + `clients.claim`.
- navigate·`.html`·`.json`·`/` → **network-first** (`cache:'no-store'`), 실패 시 캐시 → `./`.
- 이미지(png/jpg/gif/svg/ico/webp) → cache-first. mp4는 브라우저 기본.
- 캐시 이름: `simhwa-ggobuk-shell-v1`.
- 햄버거 메뉴의 `🔄 새 버전 받기`는 `registration.update()` 후 `?v=timestamp`로 리로드.

---

## 3. 수집 대상 카테고리 — 전체 목록

### 3.1 지침상 전체 = 스튜디오 25개 + 테크·AI·IT + K-컬처·연예·스포츠 + 세분화 7개

**스튜디오 25개 원본(실측 확인)**:

| # | 카테고리 | # | 카테고리 |
|---|---|---|---|
| 1 | 경제·재테크 | 14 | 범죄·법 |
| 2 | 기업·브랜드 이야기 | 15 | 교육·공부법 |
| 3 | 자기계발·동기부여 | 16 | 육아·가족 |
| 4 | 심리·인간관계 | 17 | 생활·살림 |
| 5 | 건강·의학 | 18 | 여행 |
| 6 | 다이어트·운동 | 19 | 연애·결혼 |
| 7 | 역사·세계사 | 20 | 사연·썰 |
| 8 | 과학·우주 | 21 | 직장·커리어 |
| 9 | 철학·인문 | 22 | 창업·사업 |
| 10 | 종교·영성 | 23 | 유튜브·크리에이터 |
| 11 | 명상·힐링 | 24 | 동물 |
| 12 | 영화·드라마 해설 | 25 | 해외 반응·국뽕 |
| 13 | 미스터리·사건 | | |

**추가 2개**: `테크·AI·IT`, `K-컬처·연예·스포츠`
**세분화 7개**: `운세`, `중드(중국드라마쇼츠)`, `정치`, `경제`, `사연`, `역사`, `미스테리` — 기존 분야를 빼고 대체하는 것이 아니라 **더해서** 넣는다.
**원칙**: `국내 검증 없음`(국내 비교 0~1편) 소재도 **빼지 않고** 배지로만 구분해 포함한다.

### 3.2 현재 실제 데이터에 쓰이는 23개 (2026-12-04 `data/2026-12-03.json`의 `meta.cats`·`filters.cats`)

```
🤖 AI 리얼일상 · 해외 반응·국뽕 · K-컬처·연예·스포츠 · 정치 · 경제 · 테크·AI·IT · 과학·우주 · 역사 · 미스테리 ·
사연 · 운세 · 중드(중국드라마쇼츠) · 범죄·법 · 생활·살림 · 건강·의학 · 다이어트·운동 ·
자기계발·동기부여 · 교육·공부법 · 여행 · 동물 · 기업·브랜드 · 직장·커리어 · 괴담·공포·실화
```

**⚠ 서로 다른 세 목록이 있다 — 손대기 전에 반드시 확인**

| 목록 | 개수 | 포함/누락 |
|---|---|---|
| 지침(action.md) | 25+2+7 | 전 분야 |
| 크롤러 시드(`SEED_QUERIES`) | 21 | `영화·드라마 해설` 포함 / **`정치` 없음** |
| 보고서 filters·화면 | 21 | **`정치` 포함** / `영화·드라마 해설` 없음 |
| 위 21개에 없는 스튜디오 분야 | 9 | 심리·인간관계, 철학·인문, 종교·영성, 명상·힐링, 영화·드라마 해설, 육아·가족, 연애·결혼, 창업·사업, 유튜브·크리에이터 |

2026-12-02 12:41에 "기존 분야가 빠졌다"는 지적을 받고 21개로 복구한 이력이 있어 **21이 의도된 값인지 25로 늘릴지는 다워니님 확인이 필요**하다. 임의로 늘리거나 줄이지 말 것.

### 3.3 편수 상한

- **조사 단계: 제한 없음.** 시드·자동완성·태그 재검색 루프를 끝까지 돌린다.
- **수록 단계: 카테고리당 최대 30편.** 30편이 안 되면 확보분만 넣고 **억지로 채우지 않는다**.
- 2026-12-02 09:25에 "5개 채워지면 더 조사 안 하는 것 아니냐"는 지적을 받아들여, 조사는 무제한·수록만 상한으로 분리했다.

---

## 4. 수집·발굴 파이프라인 — 순서대로

### 4.0 0단계: 사전 이슈 수집 (추천이 아니라 '검색어 시드')

| 소스 | 보는 것 | 역할 |
|---|---|---|
| X(트위터) | 한국·K-컬처·한국 음식/제품/기업/스포츠/여행 관련 글로벌 반응, 전 분야 밈·속보 | **이슈 트렌드 + 유튜브 검색어** |
| Reddit | r/korea, r/koreanfood, r/kpop, r/travel, r/Damnthatsinteresting, r/todayilearned, r/technology, r/sports, Hacker News, Product Hunt | 국내 유입 전 선행 소재 |
| 한국 대형 커뮤 | 에펨코리아 포텐, 디시 실시간 베스트, 클리앙, 네이트판 톡커들의 선택, 더쿠 HOT (공개글만, 회원제 제외) | 국내 반응 톤·떡밥 |
| 인스타그램 | 공개 웹 검색으로 바이럴 릴스·밈·해시태그 (계정 로그인은 하지 않음) | 해외 한국 관련 바이럴 |

**역할 분리 원칙**: 여기서 잡은 화제는 **추천 영상이 아니다.** 반드시 그 검색어로 유튜브를 실측해 조건을 통과한 것만 추천에 올린다. 조건 미달이면 `🔥 이슈·검색어` 탭에만 남긴다.

### 4.1 1단계: 유튜브 자동완성·검색 크롤링 (API 0유닛)

- 국내 트랙: `해외반응 `, `외국인 반응 `, `일본반응 `, `중국반응 ` 등 + 분야별 한국어 시드.
- 해외(영어) 원본 트랙: `foreigner reaction Korea `, `first time in Korea `, `trying Korean `, `Korea travel `, `Korean food reaction `, `why Korea ` 등 **매 회차 필수**.
- 검색 필터 `sp`:
  - 이번 주: `EgQIAxAB`
  - 이번 달: `EgQIBBAB`
  - Shorts: `EgIYAQ`
- 현재 크롤러는 **23개 분야 × 국내 3 + 해외 3 = 138시드**, 이번 주 필터, 병렬 10스레드로 검색 결과의 `ytInitialData`를 파싱한다(제목·채널·채널ID·조회수 텍스트·게시 경과·길이).
- 저장: 로컬 `data/crawled_pool.json` 최대 5,000편(최신·조회수 순), Supabase `crawled_pool` 최대 2,000행 upsert(`on_conflict=vid`).
- 실측(2026-12-03): 126+44(쇼츠) 시드로 1회 6.9초에 **신규 1,916편**, 시간당 약 950편 수집, API 0유닛. 2026-12-04에 `괴담·공포·실화`·`AI 리얼일상` 12시드를 더해 **138+44**가 됐다.

**138시드 전체 표는 부록 B** 참고.

### 4.2 2단계: 터진 영상의 태그·해시태그 재검색 루프

1. 1차 검색에서 **평소 대비 고배수** 영상을 찾는다.
2. 그 영상의 `keywords`(메타 태그)·해시태그(`#`)·제목 핵심어·**설명란의 고유 문구**(챌린지 규칙·실험 조건·사용 도구 이름 등)를 수집한다.
3. 그 태그·문구로 유튜브를 **최근 1주~1개월** 재검색해, 고정 키워드로 안 잡히는 틈새 급등 영상을 연쇄 발굴한다. (예: `365 days 3D card`, `PSA UV`, `3초 안에 찾기`)
4. 필요하면 2~3홉까지 확장한다. (실측: 카드 영상 744개 태그 → 7,445편 후보)

### 4.3 3단계: 큰 뿌리 키워드 + 자동완성 전수 (빈집 발굴용)

특정 주제를 깊게 파야 할 때(예: 트레이딩 카드) 쓰는 방식. **실측 그대로**:

| 단계 | 방법 | 실측 규모 |
|---|---|---|
| 뿌리 키워드 | `포켓몬 카드`, `포켓몬카드`, `유희왕 카드`, `원피스 카드`, `트레이딩 카드`, `스포츠 카드`, `pokemon card(s)`, `trading card`, `yugioh`, `sports card`, `ポケモンカード` 등 12종 | — |
| 자동완성 | 한국어 `ㄱ~ㅎ`, 영어 `a~z`, 일본어 `あ~わ`를 붙여 유튜브 자동완성 질의 | 538회 → 검색어 3,640개 |
| 제외어 | 시세·팩깡·개봉·언박싱·투자·PSA 등 191개 제거 | 실제 크롤링 3,449개 |
| 1차 크롤 | 검색 결과 페이지 파싱 | 20,200편 |
| 태그 확장 | 터진 영상 태그 744종 재검색 | +7,445편 |
| 후보 합계 | — | 27,645편 |
| API 실측 | `videos.list`·`channels.list` | 4,216편 · 2,623채널 |
| 기본조건 통과 | 30일·1만/2만·가입 1년 | 576편 · 330채널 |
| 소재 정밀 | 제목 + **설명란 전문** | 79채널 |
| 프레임 판독 | 스토리보드 17~20컷 | 13편 → 11편 통과 |

### 4.4 설명란(`snippet.description`) 활용 — 차별점 탐지

> 2026-12-03 지시 요지: 같은 소재로 다수가 비슷한 영상을 만들 때, 그중 **다른 것**을 찾으려면 태그·제목뿐 아니라 설명란을 봐야 한다.

- `videos.list` 응답의 `snippet.description` **전문**을 모든 후보에 대해 수집·판독한다.
- **제작 단서**: "365일 챌린지", "20만 명 시뮬레이션", "365nm UV", "3초 안에 찾기", "CLOVA AI 더빙", "8페이지 목차", "음악 크레딧", 가격 출처 등 → 카드의 `🎬 제작 방식`·`채널 공통 규칙`에 반영.
- **거르는 단서**: 할인코드·제휴 링크·오리파 라이브·PSA 블록 홍보·크라우드펀딩 링크만 있으면 **제품 홍보 채널**로 제외. 설명란이 ROM 해킹·게임 규칙이면 디지털 게임으로 제외.
- 설명란은 **DB에 전량 저장**한다(§8.3).

### 4.5 4단계: YouTube Data API 정밀 실측

| 호출 | 단가 | 용도 |
|---|---|---|
| `search.list` | 100유닛 | **가능한 한 쓰지 않는다.** 키워드 발굴은 크롤링으로 |
| `videos.list` (50개 ID) | 1유닛 | 조회수·게시일·길이·설명·태그·카테고리·topicCategories |
| `channels.list` (50개 ID) | 1유닛 | 구독자·총영상수·가입일(publishedAt) |
| `commentThreads.list` | 1유닛 | 상위 댓글 3~10개 |
| `playlistItems.list` | 1유닛 | 채널 최근 업로드 목록(평소 조회수 계산) |

- 키 2개 로테이션, 키당 하루 10,000유닛 = **하루 20,000유닛**. 쿼터는 태평양시간 자정 리셋.
- 실측 예(2026-12-03 저녁): 정밀 실측 약 400유닛 + 평소 조회수 약 900유닛 + 댓글 약 70유닛 ≈ **1,400유닛**으로 영상 3,326편·채널 2,603개·업로드 34,938편 처리.
- 429가 나면 키를 바꾸고, 그래도 막히면 크롤링 값(`views_est`)으로 대체하되 **카드에는 실측 시각을 명시**한다.

#### 4.5-1 2시간 사전 수집 `scripts/api_precollect.py` (2026-12-04 추가)

정기 보고가 시작될 때 후보·메타데이터가 이미 차 있도록, 2시간마다 미리 API를 써서 채워 두는 단계다.
실행 주체는 **GitHub Actions가 아니라 Pickle 2시간 정기 작업**(`scheduled-actions/🔄-2시간-크롤러-실행-확인`)이다. API 키·Supabase 키가 저장소 밖 `config/`에 있어 Actions secrets로는 돌지 않는다(§11 #15).

회차 동작
1. `config/youtube_api_keys.json`·`config/supabase.json` 로드 (경로: 저장소 밖 `config/`, 스크립트는 `REPO_ROOT/../../config`로 찾는다)
2. `crawl_pool.SEED_QUERIES`(23분야 × 국내 3 + 해외 3 = 138시드)에서 **국내 절반 + 해외 절반**을 커서(`data/.api_cursor.json`)로 돌려 가며 `search.list`
   - 최근 30일 `publishedAfter`, `maxResults=50`, `order`는 `viewCount`/`relevance` 교차
3. `data/crawled_pool.json` 최신 후보 중 **아직 `videos`에 없는 것**부터 최대 200편 + 2에서 발굴한 영상을 `videos.list`(50개 묶음 1유닛) / `channels.list`(50개 묶음 1유닛)로 일괄 실측
4. **가입일 1년 이내 + 방송사·언론사 키워드 제외**인 것만 `videos` / `channels` / `crawled_pool`에 적재. `videos.card_json`에 `videos.list`·`channels.list` **응답 원본 전량**(description·tags·categoryId·topicDetails·duration·statistics)을 넣는다
5. 커서 저장: `search_cursor`, `units_by_key`, `units_today`, `searches_by_key`, `exhausted_keys`, `search_exhausted_keys`, `last_result`(회차 실측치)

쿼터 배분 (2026-12-04 실측 기준)

| 항목 | 양 | 내용 |
|---|---|---|
| 메인 풀 | 키 2개 × 10,000 = **20,000유닛/일** | 태평양시간 자정 리셋. `videos.list`·`channels.list` 1유닛/호출 |
| 2시간 사전 수집 몫 | **14,400유닛** | 회당 `search.list` 최대 12회(1,200유닛) + 실측 8~30유닛 → 하루 12회 |
| 정기 보고 여분 | **5,600유닛** + 남은 search 버킷 | 아침·저녁 통합 보고의 실측·평소 조회수·댓글 |
| `search.list` 전용 버킷 | 키(프로젝트)당 **100회/일** | 메인 풀과 별개. 차면 `HTTP 429 rateLimitExceeded` + `Quota exceeded for quota metric 'Search Queries'` |

- 키 로테이션: 사용량 적은 키부터. search는 `searches_by_key`가 적은 키부터 골라 두 키가 고르게 쓰인다.
- search 버킷이 차면 **search 단계만 건너뛰고** crawled_pool 실측은 계속한다(회차 전체를 죽이지 않는다).
- `videos`는 `vid` 기준 `ignore-duplicates`로 적재한다. 이미 실측된 영상은 `videos?vid=in.(…)`로 먼저 걸러 API를 다시 사지 않으므로, 보고 회차·과거 행을 사전 수집이 덮어쓰지 않는다. 화면이 읽는 것은 `daily_reports.payload`이고 `videos`는 API 원본 보관용이다.
- `channels`·`crawled_pool`은 `merge-duplicates`로 갱신한다(구독자·총영상수는 최신값 유지).
- 회차 상한(14,400유닛)에 가까워지면 `searches_allowed`가 자동으로 줄고, 0이면 그 회차는 건너뛴다.

실측 기록 (2026-12-04 00:14~00:17 KST, 두 키 모두 search 버킷 소진 상태)

| 회차 | search | 발굴 | 실측 영상/채널 | 가입1년·방송사 제외 저장 | DB 신규(videos/channels/crawled_pool) | 사용 유닛 |
|---|---|---|---|---|---|---|
| 1차 | 0회(429) | 0 | 192 / 170 | 53 / 170 | 53 / 165 / 0 | 8 |
| 2차 | 1회 | 8 | 168 / 148 | 24 / 148 | 24 / 64 / 8 | 107 |

- 1차(수정 전): 두 키 모두 search 버킷 소진 → search 0회. 429를 전용 버킷으로 구분하지 못해 시드마다 경고·재시도가 붙었고, 실측만 수행
- 2차(수정 후): 남은 1회가 성공해 8편 발굴(50건 중 기존 중복 제외), 다음 호출에서 429 → 경고 1줄로 search 중단·실측 계속
- `videos` 900→977행, `channels` 510→739행, `crawled_pool` 2,955→2,963행

### 4.6 5단계: 필터 적용 (아래 §5 전체)

- 후보 → 30일·조회수 하한·가입 1년 → 얼굴/방송사 → 국내:해외 50:50 → 채널 1편 → 탭 중복 0 → 카테고리 30편.

### 4.7 6단계: 실제 영상 프레임 판독 (필수 · 생략 금지)

> 2026-12-03, 썸네일만 보고 넣은 75편 중 21편이 얼굴·주제 불일치로 걸러졌다. **썸네일 검수는 검수가 아니다.**

**방법 A — 스토리보드 시트 (우선)**

1. `https://www.youtube.com/watch?v={vid}` 페이지에서 `movie_player.getPlayerResponse()`의 `playerStoryboardSpecRenderer.spec`을 읽는다.
2. 유튜브가 본편에서 추출해 둔 **프레임 시트**(스크럽 프리뷰)를 내려받아, 라벨·번호를 붙인 모음 이미지로 재구성한다.
3. 롱폼은 5초 간격, 쇼츠는 1초 간격 중 **10~26컷**을 판독한다. 초당 1장 수준이라 사실상 전 구간을 훑는다.

**방법 B — 자동 프레임 4장 (A가 막힐 때)**

- 기본 프레임 + 자동 프레임 1·2·3(대략 25%·50%·75%)을 받아 영상별 4컷 모음으로 만든다.
- **한계**: 4컷 사이에 잠깐 스치는 얼굴은 놓칠 수 있다. 가능하면 A로 돌아간다.

**방법 C — 원본 화면 직접 캡처 (20초 이하 초단편)**

- 영상 엘리먼트를 canvas로 15%·50%·85% 지점에서 그려 판독한다.

**`yt-dlp`는 이 환경에서 자주 차단된다**: `ERROR: [youtube] Sign in to confirm you're not a bot`. 쿠키·JS 런타임이 없으면 실패하므로 A→B→C 순으로 대체한다. `ffmpeg`는 `imageio_ffmpeg` 바이너리로만 있을 수 있다.

**판정 기준**

| 탈락 | 통과 |
|---|---|
| 제작자·출연자(유튜버 본인)의 실사 얼굴이 정면·주요 화면에 등장 (진행자 상반신, 커플 얼굴, 상담 얼굴, 아바타 얼굴) | 손·제품·카드·자료·AI 일러스트·모션그래픽·자막·나레이션만 |
| 제목·썸네일과 실제 화면 주제가 어긋남 (드라마 요약을 다른 분야로 분류 등) | 실제 카드·실물 장치·도표가 화면에 있음 |
| 음악·직캠·브이로그·일반 타로 리딩·서비스 데모 | 도상학·미술사·신화 해설 등 정보가 붙은 카드 해설 |
| — | 드라마 배우·방송 자료·사건 보도 사진 등 **제3자 얼굴**은 탈락 사유가 아님(단 저작권·수익화 검증은 별도) |

- 판독 결과는 **CSV/표로 전수 기록**한다: `n, group, vid, channel, verdict, reason`. 통과·탈락 편수를 세어 `meta`에 남긴다.
- 통과했지만 약점이 있는 영상(밈 클립에 타인 얼굴 1컷, 정지 화면 등)은 **주의 목록**으로 따로 보고한다.

### 4.8 7단계: 외부 벤치마크 교차 비교 (매 회차)

- 비교 대상: `videoeasyy.com/hits`(주간 갱신)와 스튜디오 무료 조회(`/studio/new` — `해외(영어) 영상`, `한국 영상`).
- **목록을 복사하지 않는다.** 우리가 직접 발굴한 결과와 대조만 한다.
- 겹치면 빼지 않고 `[교차 포착]` 배지로 표시하고, ① 양쪽 겹침 ② 우리만 먼저 잡은 영상 ③ 벤치마크 신규 포착·기준 변화를 함께 보고한다.
- **화면에는 사이트 이름을 쓰지 않는다.** 배지 문구는 `교차 포착`만.
- 현재 구현 상태: 실제 비교는 **채팅 보고**로 하고 있고, `[교차 포착]` 배지는 아직 카드에 붙지 않는다(§11 TODO).

### 4.9 8단계: 국내 50 : 해외 원본 50 + 채널 1편 + 탭 중복 0

- **모든 영상 탭**(대시보드·추천·신생·급상승·괴물신생) 각각 국내 50% : 해외 원본 50%가 되도록 배치한다(2026-12-03 12:50 확정).
- 해외가 부족해 50:50을 맞출 수 없으면 **국내를 잘라서라도** 비율을 맞춘다(12-03 저녁: 국내 455·해외 184 후보 → 국내를 상한으로 컷).
- 괴물신생처럼 조건 통과작이 절대적으로 적은 탭은 6:6으로 맞추고, 50:50을 위해 뺀 국내 편수를 **채팅으로 별도 보고**한다.
- **전체 탭 통틀어 같은 채널은 1편만**(채널 중복 금지).
- **같은 영상이 두 탭에 동시에 뜨지 않는다.** 우선순위 `🦄 괴물신생 → ⚡ 급상승 → 🌱 신생채널 → 📊 대시보드 → 🎯 추천 영상`. 앞 탭이 가져간 영상은 뒤 탭에서 빼고 그룹 편수·탭 카운트를 남은 편수로 다시 센다.

### 4.10 9단계: 분석 카드 생성 (§7)

### 4.11 10단계: 배포·검증 (§9)

---

## 5. 절대 필터 & 실측 숫자 기준

### 5.1 한눈에 보는 표

| # | 조건 | 값 | 근거 |
|---|---|---|---|
| 1 | 업로드 기간 | **최근 30일 이내** | 다워니님 확정 |
| 2 | 최소 조회수 (롱폼) | **10,000회(1만) 이상** | 다워니님 확정(2026-12-02 07:54) |
| 3 | 최소 조회수 (숏폼) | **20,000회(2만) 이상** | 다워니님 확정 |
| 4 | 숏폼 정의 | **90초 이하** (그 초과는 롱폼) | 실측 규격 |
| 5 | 1시간 이내 예외 | 올린 지 **1시간 이내** 영상은 **조회수 하한 없음**, 급등 속도로만 판단 (`🔥 1시간 이내`) | 다워니님 확정(2026-12-02 19:30~) |
| 6 | 채널 가입일 | 보고일 기준 **365일(1년) 이내**. 초과 채널은 **전 탭에서 수집·수록 금지**, 몰림 목록에서도 제외 | 다워니님 확정(2026-12-03 12:45) |
| 7 | 정체성 | 순수 **얼굴 없는 개인 크리에이터** | 대전제 |
| 8 | 제외 채널 | 방송사·언론사·공공기관·공식 미디어·배급사 | 다워니님 확정(2026-12-02 08:23) |
| 9 | 국내:해외 | **전 탭 50:50** | 다워니님 확정(2026-12-03 12:50) |
| 10 | 채널 중복 | **전체 탭 통틀어 채널당 1편** | 다워니님 확정(2026-12-03 13:26) |
| 11 | 탭 중복 | **0건** (우선순위 §4.9) | 다워니님 확정 |
| 12 | 카테고리 상한 | **30편** (조사는 무제한) | 다워니님 확정(2026-12-02 09:25) |
| 13 | 신생채널 | 가입 **3개월 이내** · 구독 **100~3,000명**(오차 허용 80~3,200) | 다워니님 확정 |
| 14 | 괴물신생 | 가입 **30일 이내** · 총영상 **5편 미만** · 구독 **1,000명 이하** · 영상 조회수 **10만+** | 다워니님 확정(2026-12-03) |
| 15 | 배수 하한 | **없음** — 계산값을 그대로 보여준다 | 2026-11-30 확정(벤치마크에 하한이 없음) |
| 16 | 구독자 상·하한(추천) | **없음** — 작은 채널 고배수를 우선 배치하되 컷하지 않음 | 벤치마크에 구독자 조건 없음 |

### 5.2 숫자를 만들지 않는다 — 정정 이력

| 내가 만들었다가 걷힌 기준 | 걷힌 날 |
|---|---|
| "평소 대비 3배 이상" 커트라인 | 2026-11-30 (사이트에 배수 하한이 없음을 확인) |
| "소형 채널 우선"을 필터로 사용 | 2026-11-30 |
| "⚠ 몰림 제외" | 2026-11-30 (배지로만 구분) |

새 숫자가 필요하면 **다워니님이 정한 것인지 먼저 확인**한다. 벤치마크 원문에 없는 숫자를 "업계 통념"으로 채우지 않는다.

### 5.3 몰림 / 비몰림 / 국내 검증 없음

| 배지 | 조건 | 의미 |
|---|---|---|
| `⚠ 몰림` | 같은 소재 국내 **30일 20편 이상** | 주의 표시. **추천에서 빼지 않는다** |
| `비몰림` | 같은 소재 국내 **2~19편** | 경쟁이 덜한 소재 |
| `국내 검증 없음` | 같은 소재 국내 **0~1편** | 국내에 아직 각도가 없다 |

- "같은 소재"의 국내 편수는 유튜브 검색 3페이지까지 세고, 40편·60편은 **수집 한도값**으로 표기한다.
- 벤치마크 사이트의 원문 정의는 "최근 30일에 유난히 많이 올라온 소재"이며 숫자가 없다. 20편은 **우리 집계값**이다.

### 5.4 배수(`평소 대비 N배`) 계산

```
배수 = 이 영상 조회수 ÷ 채널 평소 조회수
평소 조회수 = 채널 최근 업로드 조회수의 중간값(median)
  · 롱폼은 최근 롱폼끼리, 숏폼은 최근 숏폼끼리 계산한다(섞지 않는다).
  · 표본이 2편 미만이면 구독자 대비로 대체하고 카드에 `표본 적음`을 표시한다.
  · 카드에는 `n=표본수`와 중간값을 함께 적는다(예: `최근 업로드 중간값 1.5만회(n=15)`).
```

- 계산식을 카드 `.whybox`의 `배수` 항목에 **그대로** 적는다. 평균과 중간값을 섞지 않는다.
- `꾸준형 %` = 같은 소재 국내 롱폼 중 채널 평소의 **1.5배** 넘게 나온 비율(벤치마크 원문).
- `대박형` = 몇 편만 크게 터진 소재. 최고 조회수 착시를 경계하는 라벨이지 제외 규칙이 아니다.

### 5.5 VPH와 VIDIO 떡상 등급

```
VPH = 총 조회수 ÷ 업로드 후 경과 시간(시간)
```

- 평균 VPH는 기간이 길면 의미가 없고(멈춘 영상도 높게 나옴), 새벽 5~6시 측정은 수면 시간대라 낮게 왜곡된다. 그래서 **측정 시각을 카드에 명시**하고, 아침 보고는 24시간 이내 조회수·배수를 주로 본다.
- `⚡ 급상승` 탭은 **업로드 72시간 이내** + 신생채널 조건을 함께 통과한 영상. `🔥 1시간 이내`는 보조 배지.
- 72시간 추적에서 **VPH가 꺾이면 자동 제외**한다(`track_72h.py`의 `is_stalled`):
  - 최근 3개 스냅샷 기준 `vph2 <= 10/hr` → 제외
  - `vph1 > 0` 이고 `vph2 < vph1 × 0.35` 이며 `vph2 < 100` → 제외 (가속이 꺾인 경우)
  - 72시간 초과 영상, 마지막 측정이 72시간 넘은 영상도 제외.
- 등급표(2026-12-02 20:09 확정, 롱폼·쇼츠 분리):

| 등급 | 롱폼 첫 1시간 | 쇼츠 첫 1시간 |
|---|---|---|
| 💥 폭발 | 10,000+ | 50,000+ |
| 🔥 강력 떡상 | 4,000+ | 10,000+ |
| 🚀 떡상 | 2,000+ | 5,000+ |
| ⚡ 상승세 | 1,000~2,000 | 2,000~5,000 |
| 🌱 반응 시작 | 300~1,000 | 500~2,000 |
| ⚪ 보통 | 300 미만 | 500 미만 |

- 결합 조건: 채널 최근 10편 평균 대비 **3배 이상**이면 `🔥 3배+`를 함께 단다.
- 배지 단계는 `🚀 떡상`·`⚡ 상승세`·`🌱 반응 시작`·`⚪ 보통` 네 단계. `💥 폭발`·`🔥 강력 떡상`은 `🚀 떡상` 배지의 말풍선에 구간으로 표시한다.

### 5.6 방송사·언론사 제외 목록(예시, 계속 추가)

SBS 뉴스 · KBS · MBC · JTBC · YTN · 연합뉴스 · 서울경제TV · KTV · EBS 다큐 · BBC News · CNN · NHK WORLD · CNA Insider · Banijay Crime 등 방송·배급 채널. 판단이 애매하면 **채널 소개·소속**을 확인해 개인 크리에이터가 아니면 제외한다.

### 5.7 얼굴 판정의 경계

- 규칙 문구는 **"본인(제작자) 얼굴"** 금지다. 선수 카드 사진, 역사 위인 일러스트, 드라마 배우, 방송 자료 화면은 이 규칙의 탈락 사유가 아니다.
- 다만 **스포츠 하이라이트·방송 클립 재사용**처럼 타인 얼굴이 화면 주역인 영상은 "얼굴 없는 제작"이라 보기 어렵고 저작권·수익화 위험도 있다. 현재 데이터에는 이런 통과 사례가 있으므로, 판단이 갈리면 **다워니님께 확인**한다(임의로 기준을 바꾸지 않는다).

---

## 6. 6개 탭 세부 기준

탭 ID(코드): `dash` · `tab1` · `new5` · `vph` · `monster` · `tab2`

### 6.1 `📊 대시보드` (`#dash`)

- 현재 실제 구성(2026-12-03 라이브):
  1. `🏆 오늘의 고배수 랭킹 — 국내·해외 원본` — 오늘 카드 전체를 배수순으로. 상단 정렬 칩 `배수순` / `조회수순` / `최신순`.
  2. `🔥 반복 흥행 소재 · 채널`
  3. `🕳️ 비몰림 빈집 — 30일 20편 미만`
- 표(`table.srt`/`table.rkt`)로 만들지만 `render()`의 `unifyDashCards()`가 표 행을 `d.cards`의 `.gcard`로 변환해 **다른 탭과 같은 카드 UI**로 보여준다. 모바일에서는 표가 카드 1열로 풀린다.
- 탭 배지(`n-dash`)는 처음 `meta.dashboard_total`(누적)을 보여주고, 중복 제거 후 **실제 남은 편수**로 다시 계산된다.
- ⚠ 지침 문구에는 "KPI 4칸 + 분포·몰림 그래프"가 남아 있으나 **현재 화면에는 KPI·그래프가 없다**(2026-12-02 08:42에 빼 달라고 함). 실제 화면이 기준이다.

### 6.2 `🎯 추천 영상` (`#tab1`)

- 조건: §5.1의 1~8 + 국내/해외 2트랙 + 롱폼/숏폼.
- 23개 분야별 그룹핑, 분야당 최대 30편.
- 필터: 분야 · 포맷(롱폼/숏폼) · 트랙(국내/해외) · 몰림(전체/⚠몰림/비몰림/국내 검증 없음) · AI(전체/🤖 AI 제작만).
- 카드: 배수·조회수·구독자·총영상·가입/업로드, `+ 떡상 이유·제작 방식`, `+ 댓글 분석`, `+ ⚠ 몰림 영상 N편`.
- `[🤖 AI 제작]`은 별도 카테고리가 아니라 각 분야 안에 두고 배지·필터로 구분한다.

### 6.3 `🌱 신생채널` (`#new5`)

- 추천 영상 전체 조건 + **채널 가입 3개월 이내** + **구독자 100~3,000명**(오차 허용 80~3,200).
- 구독자 구간 필터: `전체` / `100~300` / `300~500` / `500~1,000` / `1,000~3,000+` (`data-subs` 기준).
- 조회수 하한은 추천과 동일(롱폼 1만/숏폼 2만).
- 2026-12-03 저녁 97편(48:49).

### 6.4 `⚡ 급상승 (VIDIO 등급)` (`#vph`)

- 업로드 **72시간 이내** + 신생채널 조건 통과.
- 정렬: VPH 내림차순. 등급 배지 `🚀 떡상` / `⚡ 상승세` / `🌱 반응 시작` (+ 말풍선에 폭발·강력 구간).
- 필터: 등급 · 분야 · 포맷 · 트랙 · 몰림 · AI · 구독자 · `🔥 초신상(1시간 이내)`.
- 카드: `.vphline`에 `⚡ 2,262 VPH` + `업로드 후 16.5시간 · 총 3.7만회 ÷ 16.5시간`, `.stats3`에 조회수·채널 평소(n=)·배수.
- 72시간 추적(`crawl_tracking_history`)에서 꺾인 영상은 넣지 않는다.
- 2026-12-03 저녁 25편(14:11), 등급 rocket 2·rise 4·seed 19.

### 6.5 `🦄 괴물신생` (`#monster`)

- 조건: 가입 **30일 이내** · 총영상 **5편 미만** · 구독 **1,000명 이하** · 영상 조회수 **10만+** · 본인 얼굴 없음 · 방송사·언론사·배급사·연예인 채널 제외.
- **4조건을 모두 넘으면 `🦄 괴물신생` 배지**, 하나만 못 넘으면 **근접 채널**로 담고 어떤 조건이 빗나갔는지 밝힌다.
- 2026-12-03 실측: 21개 분야 시드 359 + 괴물채널 태그 120 → 검색 2,726회 → 후보 29,325건 → API 검증 영상 24,290편·채널 5,699개 → 채널 870개 전수 스캔. **4조건 100% 통과 0건**(조회수 10만+가 구독자를 100명 위로 끌어올려 구독 100명 미만과 구조적으로 상충) → 구독자만 1,000명 이하로 넓힌 근접 17건 → 50:50 맞춰 12편(6:6).
- 카드: `개설일·구독자·총영상수·조회수` 4칸(`.stats3.s4`) + 떡상 이유·제작 방식 + 댓글.
- 채팅 보고에 "4조건 100% 통과 N건"을 따로 적는다.

### 6.6 `🔥 이슈·검색어` (`#tab2`)

- 표가 아니라 **모바일 카드형**(`.icard.js-row`).
- 상단: `🌍 최근 30일 해외 원석 · 3줄 기획안 TOP 3` — 각 카드에 `📌 실측 근거` / `🎯 추천 제목` / `⚡ 첫 2초 훅` / `📝 3줄 기획` / `🔗 실측 원본 보기`.
- 아래: 23개 분야별 `실측 검색어` 칩(누르면 복사) + 그 분야 수록 편수·최고 배수·최고 영상.
- 검색어는 §4.0의 X·레딧·커뮤 이슈와 유튜브 자동완성에서 나온 **시드**다. 추천 영상과 역할이 다르다.
- 탭 배지(`n-tab2`)는 분야 수.

---

## 7. 카드 규격 & 분석 규격

### 7.1 JSON 카드 오브젝트 (`data/{날짜}.json`의 `cards[]`)

| 키 | 타입 | 의미 |
|---|---|---|
| `vid` | str | 유튜브 영상 ID 11자 |
| `cat` | str | 23개 분야 중 하나 |
| `topic` | str | 소재 태그(2~3단어, 예: `한국`, `POV · They`) |
| `form` | str | `long` / `short` |
| `track` | str | `kr` / `en` |
| `ai` | 0/1 | AI 제작 여부 |
| `new` | 0/1 | 신생채널 여부 |
| `title` | str | 영상 제목 원문 |
| `ch` | str | 채널명 |
| `subs` | int | 구독자 수 |
| `views` | int | 이 영상 조회수 |
| `avg10` | int | 채널 평소 조회수(최근 업로드 중간값) |
| `mult` | float | 배수 |
| `molim` | str | `molim` / `non` / `na` |
| `topic_n` | int | 같은 소재 국내 30일 편수 |
| `date` | str | 업로드일 `YYYY-MM-DD` |
| `uploaded` | str | 업로드일 `YYYY-MM-DD` (동일, 필수) |
| `joined` | str | 채널 가입일 `YYYY-MM-DD` |
| `age` | int | 업로드 후 경과 시간 |
| `sec` | int | 영상 길이(초) |
| `ch_videos` | int | 채널 총영상 수 |
| `handle` | str | 채널 핸들(없으면 빈 문자열) |
| `html` | str | 카드 HTML 전문 |

> `date`에 숫자(경과시간)를 넣으면 카드에 `업로드 95`처럼 찍힌다. **반드시 `YYYY-MM-DD` 문자열**로 넣고, `joined`·`uploaded`도 같은 형식으로 넣는다.

### 7.2 카드 HTML 해부 (그대로 복사해 값만 바꾼다)

```html
<article class="gcard js-item"
  data-form="long" data-track="kr" data-cat="해외 반응·국뽕"
  data-molim="molim" data-ai="0" data-subs="429"
  data-joined="2026-10-05" data-uploaded="2026-11-25">

  <a class="thumb" href="https://www.youtube.com/watch?v={VID}" target="_blank" rel="noopener">
    <img src="https://i.ytimg.com/vi/{VID}/hqdefault.jpg" alt="" loading="lazy">
    <span class="playbtn">▶</span>
    <span class="bg tl mult" data-tip="채널 평소 평균 대비 배수">평소의 {N}배</span>
  </a>

  <div class="ytbar">
    <a class="yt-btn" href="https://www.youtube.com/watch?v={VID}" target="_blank" rel="noopener">▶ 유튜브에서 보기 ↗</a>
  </div>

  <div class="gbody">
    <div class="chline">
      <span class="trk kr">[롱폼]</span><b>{채널명}</b>
      <span class="subs">구독 {8.5천}</span>
      <!-- 소재 태그가 아래 .bgs .bg.topic 과 같으면 이 span 은 넣지 않는다 -->
      <span class="tag">{소재}</span>
    </div>

    <div class="bgs">
      <span class="bg cat" data-tip="스튜디오 25개 분류를 이번 보고용 21개 분야로 묶은 구분">{분야}</span>
      <span class="bg topic">{소재}</span>
      <span class="bg blue" data-tip="국내 크리에이터 채널">국내</span>
      <span class="bg violet" data-tip="길이 19분 59초 · 롱폼">롱폼 19분</span>
      <span class="bg green" data-tip="채널 개설 3개월 이내 · 구독자 100~3,000명">신생</span>
      <span class="bg warn" data-tip="같은 소재 최근 30일 국내 20편 이상 몰린 구간">⚠ 몰림</span>
      <!-- 선택: bg ai / bg unicorn / bg vph / bg grade grade-rocket / bg na -->
    </div>

    <h3 class="ctitle">{영상 제목}</h3>
    <div class="whyline"><b>🔥 떡상 장치</b><span>{한 줄 요약}</span></div>

    <div class="stats3 s4">
      <div><b>{30.1만}</b><span>조회수</span></div>
      <div><b>{429}</b><span>채널 구독자</span></div>
      <div><b>{34편}</b><span>채널 총영상</span></div>
      <div><b>{96.3배}</b><span>평소 대비</span></div>
    </div>

    <div class="same"><span class="sn"><span class="snk">같은 소재 30일</span><b>{44편}</b></span></div>

    <button class="tog" type="button" aria-expanded="false"><i>+</i> 🔥 떡상 이유 · 🎬 제작 방식</button>
    <div class="togpane">
      <div class="whybox">
        <div class="wbh">🔥 떡상 이유 <span>실측 기준</span></div>
        <ul class="wbl">
          <li><b>형식</b><span>{7형식 중 하나 + 3막/구성 설명}</span></li>
          <li><b>제목</b><span>{주어·비교·숫자·따옴표 구조, 길이}</span></li>
          <li><b>썸네일</b><span>{실물 판독: 구도·타이틀 문구·포인트 단어·강조색}</span></li>
          <li><b>댓글</b><span>{가장 많이 눌린 반응과 논쟁 지점}</span></li>
          <li><b>배수</b><span>{계산식 그대로: 중간값 X(n=) 대비 Y배}</span></li>
          <li><b>채널 공통 규칙</b><span>{개설일·총영상·중간값·업로드 페이스}</span></li>
        </ul>
      </div>
      <div class="mkbox">
        <div class="mbh">🎬 추천 제작 방식</div>
        <ul class="mkl">
          <li><b>추천 형식</b><span>{형식 유지/변형 · 길이}</span></li>
          <li><b>첫 2초 · 훅</b><span>{‘당신’ 시점 전환 + 첫 문장}</span></li>
          <li><b>보완할 +1</b><span>{정보 +1 제안}</span></li>
          <li><b>채널 공식 적용</b><span>{이 채널의 규칙을 어떻게 응용할지}</span></li>
        </ul>
      </div>
      <h4>얼굴 없는 제작 각도</h4><p class="h2s">{자료·AI·모션·자막·나레이션 조합}</p>
      <h4>추천 제목</h4><p class="h2s">{제목안}</p>
      <h4>첫 2초</h4><p class="h2s">{훅}</p>
      <div class="facts">
        <div class="fact"><span>업로드</span><b>{11/16} ({404시간 전})</b></div>
        <div class="fact"><span>길이</span><b>{20:41}</b></div>
        <div class="fact"><span>영상ID</span><b class="mono">{VID}</b></div>
      </div>
    </div>

    <button class="tog" type="button" aria-expanded="false"><i>+</i> 💬 댓글 분석</button>
    <div class="togpane cmt">
      <div class="cmh">💬 실제 댓글 분석 <span class="cmn">상위 3개 · 총 213개</span></div>
      <div class="cmr"><span class="cmk ok">공감</span><span class="cmv">
        <div class="cmq">“{댓글 원문}” ♥45</div>
        <div class="cmq">“{댓글 원문}” ♥33</div>
        <div class="cmq">“{댓글 원문}” ♥31</div>
      </span></div>
      <div class="cmr"><span class="cmk bad">아쉬움</span><span class="cmv">
        <div class="cmq">“{비판·아쉬움 댓글}” ♥N</div>
        <div class="cmq">“{비판·아쉬움 댓글}” ♥N</div>
      </span></div>
    </div>

    <button class="tog" type="button" aria-expanded="false"><i>+</i> ⚠ 몰림 영상 {N}편</button>
    <div class="togpane">
      {같은 소재 최근 30일 국내 상위 10편 — 방송사·얼굴 채널 제외}
    </div>
  </div>
</article>
```

**카드 규칙**

- `article.gcard`에 **`js-item`** 클래스 필수(필터·검색이 이 클래스만 건드린다).
- `data-chvideos="{총영상}"`를 넣으면 `decorateCards()`가 4번째 칸을 자동 보정한다. `.stats3.s4`를 직접 쓰면 없어도 된다.
- `.bgs`에 `개설 MM/DD` 회색 배지는 **절대 넣지 않는다**.
- `.chline .tag`와 `.bgs .bg.topic`이 같으면 `.chline .tag`를 넣지 않는다(중복 출력 금지).
- 수치는 전부 `천/만/억` 표기. `stats3` 칸은 3개 또는 4개(`s4`)만.
- 모든 배지·태그에는 `data-tip`으로 **정확한 판정 조건**을 넣는다. 배경은 밝은 바탕(`#f4f8fb`) + 민트 테두리(`#3ee08b`).
- 각 탭 제목 옆 `ⓘ 수집 기준` 버튼(`.condbtn`)이 그 탭의 조건을 말풍선으로 보여준다. `vph`만 등급표 패널(`openGrade()`)을 연다.
- `+` 토글은 **3종**: `🔥 떡상 이유 · 🎬 제작 방식` / `💬 댓글 분석` / `⚠ 몰림 영상 N편`. 현재 데이터는 앞 2종만 있고 3종째가 빠져 있다(§11).

### 7.3 `🔥 떡상 이유` — 7가지 형식 + 공통 4규칙

| 형식 | 정의 | 비중(표본 148장) |
|---|---|---|
| 이야기형 | 기승전결 3막. 위기가 두 번 오는 고리 | 33% |
| 문답형 | 시청자가 실제로 묻는 질문 3개에 답 | 27% |
| 목록형 | 5~7개 항목, 순서를 예상과 다르게 | 17% |
| 체험·실험형 | 직접 해보거나 써본 과정 | 8% |
| 뒤집기형 | 통념을 먼저 말하고 "그런데"로 뒤집기 | 7% |
| 인물형 | 한 사람을 축으로 장면을 끌고 감 | 6% |
| 비교형 | 둘을 나란히 놓고 차이만 | 1% |

**공통 4규칙**
1. **제목과 첫 2초 분리**: 제목은 결과·숫자, 첫 2초는 **"당신" 시점**으로 전환. 첫 문장의 4대 실수(지연·혼란·남의 얘기·무관심)를 피한다.
2. **댓글 역추적**: 조회수보다 **댓글 수**를 본다. 댓글이 많은 영상에서 논쟁·열광 지점을 건진다.
3. **정보 +1**: 기존 영상에 없는 정보 1개를 더하고 출처·AI 표기를 붙인다.
4. **썸네일 분리**: 썸네일은 제목을 반복하지 않고, 제목에 없는 반전·숫자를 한 단어로 찌른다.

**떡상 이유 6항목**(카드 `.whybox`): 형식 / 제목 / 썸네일 / 댓글 / 배수 / 채널 공통 규칙.
- `썸네일`은 **실물 이미지를 내려받아** 읽은 구도·문구·포인트 단어·강조색을 적는다. 제목과 썸네일 안 타이틀을 구분한다.
- `채널 공통 규칙`은 **그 채널의 다른 영상들**에서 뽑는다: 개설일·총영상·최근 중간값(n=)·주당 업로드 페이스.

**추천 제작 방식 4항목**(`.mkbox`): 추천 형식 / 첫 2초·훅 / 보완할 +1 / 채널 공식 적용. 그 아래 `얼굴 없는 제작 각도`·`추천 제목`·`첫 2초`·`facts`.

### 7.4 댓글 분석

- 실제 상위 댓글에서 **공감·열광 3개 + 아쉬움·비판 2개**를 뽑아 원문 인용 + 좋아요 수와 함께 넣는다.
- 비로그인 유튜브 화면은 총 댓글 수를 표시하지 않으므로, 상위 스레드와 좋아요 수를 기록한다. `commentThreads.list`를 쓰면 좋아요·답글 수를 얻을 수 있다.
- 현재 데이터는 **공감 3개만** 있고 아쉬움 2개가 빠져 있다(§11 TODO).

### 7.5 배지 말풍선 문구(그대로 쓸 것)

| 배지 | `data-tip` |
|---|---|
| `⚠ 몰림` | 같은 소재 최근 30일 국내 20편 이상 몰린 구간 |
| `비몰림` | 같은 소재 최근 30일 국내 2~19편 |
| `국내 검증 없음` | 같은 소재 최근 30일 국내 비교 영상이 0~1편 |
| `롱폼`/`숏폼` | 길이 {N분 N초} · 롱폼 / 길이 {N초} · 숏폼 |
| `🤖 AI 제작` | AI 생성·AI 편집 영상 |
| `🌱 신생` | 채널 개설 3개월 이내 · 구독자 100~3,000명 |
| `🦄 괴물신생` | 가입 1달 이내 · 총 영상 5편 미만 · 구독자 1,000명 이하 · 조회수 10만+ · 본인 얼굴 없는 채널 |
| `국내` | 국내 크리에이터 채널 |
| `해외 원본` | 해외(영어) 원본 채널 · 얼굴 없는 개인 크리에이터 |
| `🚀 떡상` | VIDIO 등급 · 롱폼 첫 1시간 300/1,000/2,000 기준 |
| `평소의 N배` | 채널 평소 평균 대비 배수 |
| `N VPH` | 업로드 후 경과시간으로 나눈 시간당 조회수 |

### 7.6 수익 창출 안전도 검증 모달 (index.html 내장)

- 모든 카드의 `ytbar`에 `🛡️ 수익 검증` 버튼을 자동 부착한다(`attachAuditButtons`).
- **18대 고위험 니치**와 **12대 체크리스트**로 0~12점을 매긴다: 10점 이상 🟢 안전 / 7~9점 🟡 각색 필수 / 7점 미만 🔴 고위험.
- 18대: AI 양산형 소설, AI 상식·잡학, 명언·동기부여, TV 방송 장면 모음, 틱톡·릴스 모음, Reddit/사연 읽어주기, 뉴스 읽어주기, 기존 음악 변형, 팟캐스트 하이라이트, 무언 리액션, 반복 동물 구조, AI 가짜 재난, 유명인 가짜 사망, 무의미 AI 합성, 가짜 영화 예고편, AI 의료 조언, AI 금융·투자 조언, AI 법률·정치 전문가.
- 위험 매칭 시 **우회 제작 전략(Pivot)** 문구를 보여준다(예: 사연 → "직접 작성한 대본 + 위기가 두 번 오는 고리 구조").
- `교체 테스트(Swap Test)`: 채널명을 가리고 바꿨을 때 구별되는지 진단.
- 이 모달은 클라이언트 계산이다. **판정 근거를 카드 데이터로 저장하지 않는다**(필요하면 `card_json`에 넣는다).

---

## 8. DB 스키마 & 데이터 적재

Supabase 프로젝트 테이블 9개(2026-12-04 OpenAPI 실측, `daily_rankings`·`sync_status` 추가). 컬럼은 **실제 타입 그대로**다.

### 8.1 테이블

```sql
-- 회차 페이로드 (화면이 가장 먼저 읽는 곳)
daily_reports(
  report_date text,          -- 'YYYY-MM-DD' (사실상 PK)
  label       text,          -- '2026-12-03 (오늘)'
  total_count int,           -- 그날 추천 편수
  payload     jsonb,         -- §8.2 전체 JSON
  updated_at  timestamptz
)

-- 영상 단위 적재
videos(
  vid text, channel_id text, cat text, title text, form text, track text,
  views int64, mult numeric, vph numeric, grade text,
  is_ai bool, molim text, is_unicorn bool, is_new bool,
  published_at timestamptz, report_date text,
  card_json jsonb,           -- 카드 원본 + API 원본
  updated_at timestamptz
)

-- 채널 단위 적재
channels(
  channel_id text, name text, subscribers int64, video_count int,
  published_at timestamptz, is_unicorn bool, is_new bool, updated_at timestamptz
)

-- 크롤러 후보 풀 (API 0유닛)
crawled_pool(
  vid text, cat text, query text, title text, channel_name text, channel_id text,
  views_est int64, published_text text, length_text text, crawled_at timestamptz
)

-- 72시간 조회수 스냅샷
crawl_snapshots(id bigint, vid text, views int64, ts bigint, iso timestamptz)

-- 찜 서버 동기화
bookmarks(
  vid text, status text, memo text,
  created_at timestamptz, updated_at timestamptz, user_id uuid, payload jsonb
)

-- 톡방 회원 명단(가입 닉네임 1회 사용)
allowed_members(nickname text, claimed_by uuid, claimed_at timestamptz)

-- 파이썬 DB 갱신 시각(하트비트) — 화면 상단 🔄 배지용 (2026-12-04 추가)
sync_status(
  id text,                   -- PK = 스크립트명 (crawl_pool / track_72h / api_precollect / save_daily_rankings …)
  source text,               -- 같은 값(사람이 읽는 출처명)
  last_updated_at timestamptz,  -- 마지막 실행 완료 시각(UTC 저장, 화면에서 KST 변환)
  detail jsonb               -- {"status":"ok","at_kst":"…","rows":260, …} 회차 상세
)
```

### 8.2 `daily_reports.payload` 구조 (필수 키)

```json
{
  "meta": {
    "date": "2026-12-03",
    "label": "2026-12-03 (오늘)",
    "generated": "2026-12-03T18:35+09:00",
    "total": 82, "long": 73, "short": 9, "ai": 21,
    "molim": 5, "non": 15, "na": 16,
    "new": 97, "cats": ["...21개..."], "dashboard_total": 203,
    "vph": {
      "count": 25, "fresh": 0, "measured_at": "2026-12-03T18:35+09:00",
      "long": 23, "short": 2, "ai": 14,
      "cats": ["⚡ 급상승 (VIDIO 등급)"],
      "grades": {"rocket": 2, "rise": 4, "seed": 19, "norm": 0},
      "grade_basis": "VIDIO 첫 1시간 기준 ..."
    },
    "monster": 12,
    "monster_measured_at": "2026-12-03T18:35+09:00"
  },
  "cards": [ /* §7.1 카드 오브젝트 전체 (모든 탭의 원본) */ ],
  "groups": [ {"cat":"해외 반응·국뽕","count":7,"long":5,"short":2,"ai":0,"html":"<article...>"} ],
  "new_groups": [ ... ],
  "vph_groups": [ ... ],
  "monster_groups": [ ... ],
  "filters": { "cats": [ ... ] },
  "dash":   { "html": "<section class=\"pane active\">...</section>" },
  "issues": { "html": "<section class=\"pane\" id=\"tab2\">...</section>" }
}
```

- `render(d)`가 읽는 필수 `meta` 키: `label, total, cats, ai, molim, non, na, new, long, short, dashboard_total, vph.count, monster`. 하나라도 없으면 탭 배지·상단 칩이 `undefined`가 된다.
- `groups/new_groups/vph_groups/monster_groups`의 각 항목은 `cat,count,long,short,ai,html` 필수.
- `dash.html`/`issues.html`은 **문자열 HTML**이다. `<section>`으로 감싸고, `render()`가 앞뒤 `<section>` 태그를 잘라 pane에 넣는다.

### 8.3 API 원본 전량 저장 규칙 (2026-12-03 확정)

> 2026-12-03 지시 요지: API가 주는 메타데이터를 **버리지 말고 DB에 전량 저장**하고 분석에 활용한다.

- `videos.list`·`channels.list` 응답을 **버리지 않는다**. 현재 관례:
  - `videos.card_json.api` ← `snippet`(제목·**설명란 전문**·`tags`·`categoryId`·`defaultAudioLanguage`·`thumbnails`) + `contentDetails`(`duration`) + `statistics`(조회·좋아요·댓글) + `topicDetails`(`topicCategories`)
  - `videos.card_json.channel` ← `channels.list` 원본(구독자·총영상·`publishedAt`·설명 등)
- 별도 컬럼이 필요하면 `videos`에 `api_meta jsonb`를 추가해도 되지만, **기존 `card_json` 관례를 깨지 않는다**. OpenAPI상 현재 `videos`에 `description`/`tags` 전용 컬럼은 없다.
- 실측(2026-12-03): `videos` 900행, `channels` 510행, `crawled_pool` 2,271행, `crawl_snapshots` 772행. 뿌리검색 후보 522편의 API 응답 전문이 `card_json.api`에 들어 있다.
- `daily_reports.payload`에는 `card_root` 같은 보조 키로 퍼널 수치를 남길 수 있다(기존 키는 보존).

### 8.3-1 `videos.card_json` 분석 완료 마킹 규칙 (2026-12-04 확정)

> 목적: **Pickle 2시간 작업과 Claude Code가 같은 영상을 두 번 분석하지 않게** 하는 표식. 분석 결과를 DB에 남기고, 다음 작업자는 미분석 후보만 집는다.

**필드 (모두 `videos.card_json` 최상위)**

| 키 | 타입 | 값 |
|---|---|---|
| `analyzed_at` | str | ISO 8601 +09:00 (예 `2026-12-04T01:10:00+09:00`) |
| `analyzed_by` | str | `pickle-2h` (2시간 작업) · `report-YYYY-MM-DD` (정기 보고 수록분 백필) · `claude-code` |
| `pass_status` | str | `pass` \| `reject` |
| `reject_reason` | str\|null | 아래 분류 문구 + 근거 한 줄 |
| `analysis` | obj | 선택. `frame_check{method,cuts}`, `why_up{...}`, `how_to_make{...}`, `views_mult`, `channel_median`, `channel_median_n`, `note` |

**반드시 지킬 것**

1. **병합 업데이트만 한다.** `card_json`을 새 객체로 통째 덮어쓰면 `api`·`channel`·`source`(§8.3)가 날아간다. 반드시 ① 행의 `card_json`을 읽고 ② 키를 더한 뒤 ③ **`card_json` 한 컬럼만** PATCH 한다.
   ```bash
   # 읽기
   curl -s "$SB_URL/rest/v1/videos?select=card_json&vid=eq.{VID}" -H "apikey: $SB_KEY" -H "Authorization: Bearer $SB_KEY"
   # 병합 후 쓰기 (본문 예시)
   # PATCH /rest/v1/videos?vid=eq.{VID}  {"card_json": {...기존 + analyzed_at 등...}}
   ```
2. **프레임 판독 뒤에만 마킹한다.** 썸네일·제목만 보고 `analyzed_at`을 쓰지 않는다(§4.7). `analysis.frame_check.method`에 실제 방법을 적는다: `storyboard`(스크럽 프리뷰 10~26컷) 또는 `4frame`(맥스+25·50·75%).
3. **탈락도 반드시 마킹한다.** 탈락을 남기지 않으면 매 회차 같은 영상을 다시 검수한다.
4. **과거 보고 수록분**은 `analyzed_by: "report-YYYY-MM-DD"`로 백필한다(이미 카드로 발행된 것 = 통과).

**탈락 사유 분류(문구 통일)**

| 사유 | 문구 시작 |
|---|---|
| 본인 얼굴 | `얼굴 노출 — ` |
| 방송사·공식 | `방송사 프로그램 — ` / `공식 채널 — ` |
| 기본조건 | `기본조건 미달 — ` (30일·1만/2만·가입 1년·구독 조건 중 무엇인지 명시) |
| 자료 재사용 | `뉴스·시민 영상 재사용 — ` |
| 주제 불일치 | `주제 불일치 — ` |

**미분석 후보 조회 (PostgREST)**

```bash
# 분석 안 된 후보만
curl -s "$SB_URL/rest/v1/videos?select=vid,cat,title,views,form,track,published_at&card_json->>analyzed_at=is.null&order=views.desc&limit=200" \
  -H "apikey: $SB_KEY" -H "Authorization: Bearer $SB_KEY"

# 통과/탈락 집계
curl -s "$SB_URL/rest/v1/videos?select=vid,card_json->>pass_status&card_json->>analyzed_by=eq.pickle-2h" \
  -H "apikey: $SB_KEY" -H "Authorization: Bearer $SB_KEY"
```

- 2026-12-04 01:10 기준: `videos` 신규 후보에서 **37편 검수 완료**(통과 27 / 탈락 10, 스토리보드 13 + 4컷 24), 12-03 보고 수록분 **130행 백필** 완료. 미분석 잔여 838행.

### 8.4 payload 크기 관리

- 실측: 2026-12-02 4.95MB, 2026-12-03 2.35MB. **5MB에 가까워지면 모바일 첫 로딩이 눈에 띄게 느려진다.**
- `cards[].html`과 `groups[].html`이 같은 카드를 두 번 담는 구조라 중복이 크다. 줄여야 하면 **`cards`에는 메타만 남기고 html은 `groups`에만** 두는 방식이 가장 효과적이다. 단 `render()`의 `unifyDashCards()`·`dedupeTabs()`가 `d.cards[].html`을 쓰므로 **코드 수정이 함께 필요**하다.
- 회차가 지나도 `daily_reports`는 날짜별 1행을 유지한다(덮어쓰기).

### 8.5 JSON ↔ Supabase 동기화 절차

```bash
# 1) 로컬 JSON 생성/수정 → 문법 검사
python3 -c "import json;json.load(open('data/2026-12-03.json'))"

# 2) Supabase에 payload upsert (환경변수 사용, 키를 파일에 쓰지 않는다)
export SB_URL="<SUPABASE_PROJECT_URL>"
export SB_KEY="<SUPABASE_SERVICE_OR_SECRET_KEY>"
python3 - <<'PY'
import json, os, urllib.request
date = "2026-12-03"
payload = json.load(open(f"data/{date}.json", encoding="utf-8"))
body = json.dumps({
    "label": payload["meta"]["label"],
    "total_count": payload["meta"]["total"],
    "payload": payload,
}, ensure_ascii=False).encode()
req = urllib.request.Request(
    f"{os.environ['SB_URL']}/rest/v1/daily_reports?on_conflict=report_date",
    data=body, method="POST",
    headers={"apikey": os.environ["SB_KEY"], "Authorization": "Bearer " + os.environ["SB_KEY"],
             "Content-Type": "application/json",
             "Prefer": "resolution=merge-duplicates,return=minimal"},
)
print(urllib.request.urlopen(req, timeout=60).status)  # 201/204
PY
```

- **PATCH만 하면 `updated_at`이 갱신되지 않는다.** 필요하면 본문에 `"updated_at": "<ISO>"`를 넣는다.
- 갱신 후 반드시 재조회로 확인한다:
  ```bash
  curl -s "$SB_URL/rest/v1/daily_reports?report_date=eq.2026-12-03&select=report_date,total_count,payload->meta" \
    -H "apikey: $SB_KEY" -H "Authorization: Bearer $SB_KEY"
  ```
- 화면은 Supabase를 먼저 읽으므로 **JSON만 고치고 Supabase를 안 고치면 사용자에게는 옛 데이터가 보인다.** 반드시 둘 다 갱신한다.
- payload upsert 를 마쳤으면 상단 `🔄 DB 갱신` 시각도 남긴다(§8.6):
  ```bash
  python3 scripts/db_heartbeat.py daily_reports --detail '{"date":"2026-12-03"}'
  ```

### 8.6 `sync_status` — 파이썬 DB 갱신 시각 하트비트 (2026-12-04 구축)

화면 상단 날짜줄 오른쪽 `🔄 DB 갱신 MM.DD HH:MM` 배지의 원본이다. 각 스크립트가 **실행을 마칠 때** 자기 이름으로 한 행을 덮어쓴다.

- 기록: `scripts/db_heartbeat.py`의 `beat(스크립트명, detail={...})`. `crawl_pool.py`·`track_72h.py`·`api_precollect.py`·`save_daily_rankings.py`가 끝에서 한 줄만 호출한다.
  - `track_72h`처럼 대상이 0편이어도 완료했으면 기록한다(살아 있음 표시).
  - `--dry-run`·`--csv`처럼 DB를 실제로 쓰지 않은 실행은 기록하지 않는다.
  - 기록 실패는 stderr 경고만 남기고 본 작업을 실패시키지 않는다(타임아웃 8초).
- 값: `last_updated_at` 은 UTC ISO(초 단위). KST 변환은 화면이 한다(+9시간 고정 오프셋, 한국은 서머타임 없음).
- 권한: `SELECT`만 anon·authenticated(RLS 정책 `sync_status_public_read`), 쓰기는 `service_role`(secret key). publishable 키로는 읽기만 된다 — 2026-12-04 실측(읽기 200, 쓰기 401).
- 화면: 최신 `last_updated_at` 하나를 골라 `🔄 DB 갱신 12.04 00:27` 꼴로 표시하고, `title`에 최근 스크립트 이름들을 넣는다.
- 확인:
  ```bash
  python3 scripts/db_heartbeat.py                                  # 테이블 현재 상태
  python3 scripts/db_heartbeat.py crawl_pool --detail '{"n":1}'   # 수동 점검 기록
  ```
- 생성 DDL(1회, Supabase SQL Editor): `scripts/sql/create_sync_status.sql`
  ```sql
  create table if not exists public.sync_status (
    id text primary key, source text,
    last_updated_at timestamptz not null default now(), detail jsonb);
  alter table public.sync_status enable row level security;
  create policy sync_status_public_read on public.sync_status
    for select to anon, authenticated using (true);
  grant select on public.sync_status to anon, authenticated;
  grant all on public.sync_status to service_role;
  ```

### 8.7 `daily_rankings` — 날짜별·탭별 순위 (2026-12-04 구축)

회차가 지나도 남는 **순위 이력**을 담는 표다. `videos`는 `vid`가 PK라 영상 하나에 마지막 상태만 남지만, 이 표는 `(report_date, tab, video_id)`가 PK라 **같은 영상이 여러 날에 몇 위였는지** 남는다.

```sql
create table if not exists public.daily_rankings (
  report_date date not null, tab text not null, rank int not null, video_id text not null,
  channel_name text, title text, category text,
  views bigint, ratio numeric, vph numeric, duration_sec int, is_domestic boolean,
  joined_at date, uploaded_at date,
  rank_diff int,            -- 전일 순위 - 오늘 순위 (양수=상승). NEW/REENTRY는 null
  status text,              -- NEW | REENTRY | UP | DOWN | SAME
  updated_at timestamptz not null default now(),
  primary key (report_date, tab, video_id)
);
create index if not exists dr_video on public.daily_rankings (video_id);
grant all on public.daily_rankings to service_role;   -- 없으면 REST가 403(42501)로 막힌다
```

- DDL 원본: `scripts/sql/create_daily_rankings.sql` (이미 만들어져 있고, 없을 때만 다시 실행).
- 적재: **`python3 scripts/save_daily_rankings.py --date {YYYY-MM-DD}`** — 회차 JSON을 만든 **뒤에** 매번 돌린다. `--date A B`로 여러 날, `--all`, `--dry-run`, `--csv {경로}`도 된다.
- 탭 배정: 영상마다 **한 탭만**. 우선순위 `monster → vph → new5 → dash → tab1`(`index.html`의 `dedupeTabs()`와 같은 순서). 표시되지 않는 잉여 카드(회차 JSON의 `cards`에만 남은 것)는 넣지 않는다.
- 순위 규칙: 탭 안에서 `ratio`(배수) 내림차순, `vph`(급상승) 탭만 `vph` 내림차순. 동률은 조회수 내림차순, 그다음 영상ID. (배수·VPH는 §5.4·§5.5 계산값을 그대로 쓴다 — 새 기준을 만든 것이 아니다.)
- 전일: `daily_rankings`에 적재된 날짜 중 오늘보다 작은 **가장 최근 회차**(달력상 어제가 아님). 전일 같은 탭에 같은 영상이 있으면 `rank_diff`, 없으면 그 이전 회차 등장 여부로 `NEW`/`REENTRY`.
- RLS는 **켜고 정책 없음**: publishable 키로는 읽기·쓰기 불가, `secret_key`(service_role)는 통과. 화면에서 읽어야 하면 파일 주석의 select 정책을 실행한다.
- 2026-12-04 백필 완료: `2026-12-02` 210행 + `2026-12-03` 232행 = **442행**(재실행해도 upsert로 같은 442행). 12-03은 12-02 대비 `UP 4 · DOWN 7 · NEW 221`(두 회차 모두 카드에 뜬 영상이 12편뿐이라 대부분 NEW).

### 8.8 인증·보관함 구조

- 로그인: Supabase Auth 이메일/비밀번호. 아이디를 `{id}@simhwa.local`로 변환해 쓴다(이메일·전화번호 수집 없음).
- 회원가입: `allowed_members`의 톡방 닉네임과 대조 → `check_member_nickname(p_nick)` → 계정 생성 → `claim_member_nickname(p_nick)`로 1회 사용 처리.
- 로그인 없이도 **찜·보관함은 localStorage로 동작**한다(`simhwa_bookmarks_v1`). 로그인하면 서버와 병합한다.
- `bookmarks` 저장 형태는 DB 컬럼 변형을 견디도록 4가지를 순서대로 시도한다: `uid_payload` → `uid_memo` → `vid_payload` → `vid_memo`(마지막 성공 형태를 `simhwa_remote_shape_v1`에 기억).
- Supabase 프로젝트 설정에서 **Confirm email은 꺼야** 가입 직후 로그인이 된다. 켜져 있으면 앱이 안내 문구를 띄운다.
- `allowed_members` 명단·`bookmarks` 내용은 **개인정보**다. 문서·로그·보고에 옮겨 적지 않는다.

---

## 9. 배포·검증 런북

### 9.1 회차 표준 절차 (복사해서 순서대로)

```
[ ] 0. git pull --rebase origin main   (크롤러 봇 커밋과 충돌 방지)
[ ] 1. data/dates.json 확인 → 오늘 날짜 파일 존재 여부
[ ] 2. 후보 확보: 전 회차 cards + crawled_pool + 새 크롤(138시드)
[ ] 3. API 정밀 실측 (videos 50개 배치 · channels 50개 배치)
[ ] 4. 필터: 30일 → 1만/2만 → 가입 1년 → 방송사 → 얼굴(프레임)
[ ] 5. 국내:해외 50:50 배치 → 채널 1편 → 탭 우선순위 중복 제거
[ ] 6. 카드 분석 작성 (떡상 이유·제작 방식·댓글·몰림)
[ ] 7. JSON 생성: meta/cards/groups/new_groups/vph_groups/monster_groups/filters/dash/issues
[ ] 8. json.load 검사 → 편수·비율·중복 자체 검사
[ ] 9. Supabase daily_reports upsert → 재조회로 meta 확인
[ ] 9b. python3 scripts/save_daily_rankings.py --date {날짜} → daily_rankings 적재(순위·전일 변동) 확인
[ ] 9c. 검수한 영상 card_json에 analyzed_at·pass_status·reject_reason·analyzed_by 병합 마킹 (§8.3-1, api/channel 덮어쓰기 금지)
[ ] 10. git add data/{날짜}.json data/dates.json → commit → push
[ ] 11. GitHub Pages 빌드 success 확인
[ ] 12. 라이브 검증: 6탭 편수 · 중복 0 · 채널 중복 0 · 모바일 390px · 날짜 · 재생
[ ] 13. 채팅 보고 (총평·비교·한계) + 근거 MD 저장
```

### 9.2 git

```bash
cd <simhwa-ggobuk 저장소 루트>
git pull --rebase origin main

git add data/2026-12-03.json data/dates.json HANDOVER.md
git commit -m "2026-12-03 저녁 통합 보고 — 추천 82·신생 97·급상승 25·괴물 12"
git push origin main
```

- 크롤러 봇이 2시간마다 `data/crawl_tracking_history.json`·`data/crawled_pool.json`을 커밋한다. **push 전에 항상 rebase**한다.
- `.build/`·`og-thumb-v2~v4.png` 같은 미추적 파일은 `git add .`로 넣지 않는다.
- 커밋 메시지는 `날짜 + 회차 + 핵심 편수` 형태.

### 9.3 GitHub Pages

- 설정: `Deploy from a branch` → `main` / `(root)`. `.nojekyll` 필수.
- 빌드 확인:
  ```bash
  gh api repos/sachassa/simhwa-ggobuk/pages/builds/latest --jq '.status,.commit'
  ```
  `status=built`가 될 때까지 기다린다(보통 30~90초).
- 강제 새로고침: 사용자 폰에서는 햄버거 → `🔄 새 버전 받기`. 또는 `?v=timestamp`.

### 9.4 라이브 검증 체크리스트

```
[ ] https://sachassa.github.io/simhwa-ggobuk/?d={날짜} 가 열린다
[ ] 탭 6개: 대시보드 / 추천 / 신생 / 급상승 / 괴물신생 / 이슈
[ ] 탭 배지 숫자 = 실제 카드 수 (중복 제거 후)
[ ] 같은 영상이 두 탭에 없다 (5개 영상 탭 합집합 = 전체)
[ ] 같은 채널이 두 번 없다
[ ] 모든 카드에 가입일·업로드일이 YY.MM.DD로 보인다 (YYYY나 숫자만 나오면 실패)
[ ] `개설` 회색 배지 0건
[ ] `.chline .tag`와 `.bgs .topic` 중복 0건
[ ] 조회수·구독자가 천/만/억으로만 보인다
[ ] 390px에서 카드 1열, 필터 줄바꿈, 탭 3×2줄, 글자 잘림 없음
[ ] 썸네일 클릭 → 카드 안 재생 → 다른 탭 이동 시 재생 정지
[ ] 배지 터치 → 말풍선, 바깥 터치로 닫힘
[ ] `ⓘ 수집 기준`이 그 탭 조건과 일치
[ ] 새로고침 후에도 최신 JSON이 보인다 (SW 캐시 아님)
```

### 9.5 롤백

- 데이터만 되돌리면 되는 경우: `git revert <commit> && git push` → Pages 재빌드. Supabase도 같은 날짜 payload를 이전 값으로 되돌린다.
- 코드(`index.html`)는 태그 없이 main만 쓰므로 revert가 가장 빠르다. **삭제보다 revert를 우선**한다(원본 보존).
- 되돌린 뒤에는 §9.4를 다시 확인한다.

---

## 10. 파일·설정·비밀값

### 10.1 비밀값 취급 (Public 저장소)

| 파일/환경변수 | 내용 | 저장 위치 | 저장소 포함 |
|---|---|---|---|
| `config/youtube_api_keys.json` | `{"keys":["...","..."],"quota_per_key":10000,"updated_at":"..."}` | **작업 폴더(저장소 밖)** | ❌ 절대 금지 |
| `config/supabase.json` | `{"url":"...","publishable_key":"...","secret_key":"..."}` | 작업 폴더(저장소 밖) | ❌ 절대 금지 |
| `SUPABASE_URL` | Actions/로컬 환경변수 | GitHub Secrets | ❌ |
| `SUPABASE_SECRET_KEY` | Actions/로컬 환경변수 (service_role급) | GitHub Secrets | ❌ |
| `index.html`의 `SB_URL`/`SB_KEY` | 프로젝트 URL + **publishable** 키 | 코드 인라인 | ✅ 공개 가능(설계상 공개 키) |

- YouTube API 키는 **GitHub Actions에서 쓰지 않는다**(크롤러는 API 0유닛). 분석 단계에서만 로컬 config를 읽는다.
- 문서·이슈·커밋 메시지에 키 값을 절대 붙이지 않는다. 예시는 반드시 `<SUPABASE_PROJECT_URL>` 같은 플레이스홀더.
- 실수로 커밋했다면: 즉시 키 회전 → `git filter-repo`로 이력 제거 → force push → Supabase/Google 콘솔에서 폐기.

### 10.2 로컬 보조 파일(저장소 밖, 백업용)

| 경로 | 내용 |
|---|---|
| `reports/유튜브-실측근거-{날짜}.md` | 회차별 수집 경로·수량·탈락 사유·한계 |
| `reports/유튜브-트렌드-통합보고-{날짜}.html` | 회차별 단일 HTML 스냅샷 |
| `reports/영상이지-실측-조건-근거표-2026-11-30.md` | 벤치마크 사이트 원문·채널 21편 실측 근거 |
| `reports/스튜디오-25카테고리-전수실측-분석-2026-12-02.md` | 25개 분야 무료 조회 30회 실측 |
| `reports/57편-떡상이유-제작방식-2026-12-02.md` | 카드별 분석 전문(57편) |
| `reports/유튜브-재조사-실측근거-2026-12-02.md` | 21개 분야 206편 통합 실측 |
| `reports/괴물신생-전카테고리-실측조사-2026-12-03.md` | 괴물신생 퍼널 |
| `reports/랭킹형-전수검증-2026-12-03.md` | 프레임 판독 방법·탈락 사유 |
| `reports/트레이딩카드-뿌리검색-발굴-2026-12-03.md` | 뿌리 키워드·자동완성·설명란 분석 실측 |
| `config/youtube_api_keys.json` | YouTube API 키 2개 (저장소 밖, Public 저장소에 올리지 않는다) |
| `config/supabase.json` | Supabase `url`·`publishable_key`·`secret_key` (저장소 밖) |
| `data/.api_cursor.json` | API 사전 수집 커서·쿼터 사용량 (gitignore된 로컬 파일) |

### 10.3 유용한 명령

```bash
# 크롤러 수동 1회
gh workflow run crawl-24h.yml
gh run list --workflow=crawl-24h.yml --limit 5

# API 사전 수집 수동 1회 (워크스페이스 루트에서 — config/가 저장소 밖이라 로컬 경로로만 돈다)
python3 work/simhwa-ggobuk/scripts/api_precollect.py
python3 work/simhwa-ggobuk/scripts/api_precollect.py --max-searches 1 --dry-run   # 점검(DB 안 씀)
cat work/simhwa-ggobuk/data/.api_cursor.json   # 커서·쿼터·최근 회차 실측치

# Pages 빌드 상태
gh api repos/sachassa/simhwa-ggobuk/pages/builds/latest --jq '.status,.commit'

# 로컬 JSON 검사(편수·중복)
python3 - <<'PY'
import json, re, collections
d = json.load(open('data/2026-12-03.json', encoding='utf-8'))
print('meta', d['meta']['total'], d['meta']['new'], d['meta']['monster'])
vids, chans = [], []
for k in ('groups','new_groups','vph_groups','monster_groups'):
    for g in d.get(k, []):
        vids += re.findall(r'watch\?v=([A-Za-z0-9_-]{11})', g['html'])
        chans += re.findall(r'<div class="chline">.*?<b>(.*?)</b>', g['html'], re.S)
print('cards', len(vids), 'unique', len(set(vids)))
print('channels', len(chans), 'unique', len(set(chans)))
print('dupe vids', [v for v,c in collections.Counter(vids).items() if c>1])
print('dupe chans', [c for c,n in collections.Counter(chans).items() if n>1])
PY
```

---

## 11. 알려진 불일치 · 고쳐야 할 것 (2026-12-03 기준)

> 아래는 **문서·지침과 실제 코드/데이터가 어긋난 지점**이다. 손대기 전에 다워니님 의도를 확인하고, 고칠 때는 이 문서도 같이 갱신한다.

| # | 불일치 | 실제 | 고치는 방법 |
|---|---|---|---|
| 1 | `⚡ 급상승` 기간 문구 | 지침·데이터는 **72시간**, 화면 `ⓘ 수집 기준`·`COND.vph`·가이드 `gp-criteria`는 **24시간**이라고 적혀 있다 | `index.html`의 `COND.vph` 문자열과 `gp-criteria`의 급상승 항목을 72시간으로 수정. 72시간 추적·꺾임 제외 문구도 추가 |
| 2 | VPH 탭 분야 필터 | `meta.vph.cats`가 `["⚡ 급상승 (VIDIO 등급)"]` 하나뿐이라, 그 칩을 누르면 `data-cat`과 불일치해 **모든 카드가 숨는다** | `render()`에서 `filterBar('vph', m.cats, true)`로 바꾸거나 `meta.vph.cats`에 실제 21개 분야를 넣는다 |
| 3 | `meta.vph.fresh` | 25로 기록되지만 카드의 `data-fresh="1"`은 **0건** | 실제 1시간 이내 편수로 계산해 넣는다 |
| 4 | 댓글 분석 | 규정은 **공감 3 + 아쉬움 2**, 데이터는 공감 3만 | `commentThreads.list`에서 비판·아쉬움 댓글 2개를 뽑아 `.cmk.bad` 블록 추가 |
| 5 | `+ ⚠ 몰림 영상 N편` 토글 | 규정은 3종, 현재 카드엔 2종 | 같은 소재 국내 상위 10편(방송사·얼굴 제외)을 토글에 넣는다 |
| 6 | `[교차 포착]` 배지 | 비교는 채팅으로만, 배지 없음 | 벤치마크 대조 결과를 `data-cross`로 저장하고 카드에 배지 추가 |
| 7 | 탭 중복 제거 위치 | `index.html`의 `dedupeTabs()`가 **브라우저에서** 제거 | JSON 생성 단계에서도 제거해 **파일·DB·화면이 같은 편수**가 되게 한다 |
| 8 | 대시보드 KPI·그래프 | 지침 문구엔 있고 화면엔 없음 | 실제 화면(랭킹 3종)이 기준. 지침 문구를 화면에 맞춘다 |
| 9 | `dates.json`의 `count` | 크롤러 봇이 갱신해 추천 편수와 어긋날 수 있음(12-03: 82) | 데이터 배포 시 `meta.total`로 덮어쓴다 |
| 10 | `videos` 테이블 | 12-03 랭킹형 탈락 21편의 옛 행이 남아 있을 수 있음 | `report_date`+`is_...` 기준으로 정리. 단 과거 회차 보존 정책 확인 후 |
| 11 | 가이드 해시 | `#guide-(arch|pwa|player|video|criteria)`에 `auth`가 빠져 `#guide-auth`로 바로 열리지 않음 | 정규식에 `auth` 추가 |
| 12 | `daily_reports.updated_at` | PATCH 시 갱신 안 됨(12-03 03:35 UTC에 멈춤) | PATCH 본문에 `updated_at` 포함 |
| 13 | 21개 vs 25개 분야 | §3.2 참고 | 다워니님 확인 후 확정 |
| 14 | 급상승 데이터에 11-30(3일 전) 영상 포함 | 72시간 기준으로는 맞지만 가이드의 "3일 전 제외" 문구와 충돌 | 문구를 72시간 기준으로 통일 |
| 15 | `api_precollect.py` 실행 위치 | GitHub Actions(`crawl-24h.yml`)에는 **없고**, Pickle 2시간 작업이 워크스페이스에서 돌린다 | 키가 저장소 밖 `config/`에 있기 때문. Actions로 옮기려면 secrets 추가 + 스크립트 키 로더 수정 필요 |
| 16 | `search.list` 전용 버킷 | 메인 풀(10,000유닛/키)과 **별개로 키당 100회/일** | 429 `rateLimitExceeded`+`'Search Queries'`가 오면 그 키의 search를 중단(스크립트가 자동). 사전 수집 12회×12회 = 144회/일은 200회(키 2개) 안에 들어오지만, 보고 회차도 search를 쓰면 빨리 마른다 |

---

## 12. 규칙 변경 이력 (왜 지금 숫자인지)

| 날짜 | 바뀐 것 | 이유 |
|---|---|---|
| 11-30 | 배수 하한 폐지, 몰림 제외 → 배지 | 벤치마크 원문에 하한이 없음. 우선 계산값을 그대로 노출 |
| 11-30 | 검색어 시드와 추천 분리 | 커뮤 이슈는 추천이 아니라 검색어 |
| 11-30 | 자동완성 → 태그 재검색 루프 | 고정 키워드만 돌면 같은 영상만 나옴 |
| 12-01 | 해외(영어) 원본 트랙 매 회차 필수 | 해외 영상이 조건에서 빠진 것을 지적받음 |
| 12-01 | 얼굴 없는 채널만 | 얼굴 브이로그가 섞인 것 지적 |
| 12-02 | 롱폼 1만 / 숏폼 2만 | 허수·극소 조회 제거 |
| 12-02 | 신생채널 3개월·100~3,000명 | 100~1,000 → 3,000으로 확대 |
| 12-02 | 방송사·언론사 제외 | 방송 뉴스 채널은 크리에이터가 아니라는 지적 |
| 12-02 | 조사 무제한·수록 30편 | 5개 채우고 멈추는 것 지적 |
| 12-02 | 얼굴 없는 4탭 → 5탭(VPH) → 6탭(괴물신생) | 기능 추가 |
| 12-02 | VIDIO 등급표(롱폼/쇼츠 분리) | 다워니님이 표를 제시 |
| 12-02 | 24시간 → 72시간 추적 | 하루 1회로는 판정 불가 |
| 12-03 | 전 카드 `가입일·업로드일` 표시, `개설` 배지 제거 | 카드에 가입일 표시 요청 |
| 12-03 | **가입 1년 초과 채널 전 탭 제외** | 오래된 채널을 빼 달라는 지시 |
| 12-03 | **전 탭 국내 50 : 해외 50** | 탭별 반반 배치 확정 |
| 12-03 | **채널당 1편** | 같은 채널 영상 중복 제거 지시 |
| 12-03 | **실제 영상 프레임 전수 판독 의무** | 썸네일만 보고 넣은 75편 중 21편 오류 |
| 12-03 | 크롤러 20 → **126시드** | 시드를 최대치로 확장하라는 지시 |
| 12-03 | **API 메타데이터·설명란 DB 전량 저장** | 메타데이터 전량 저장·분석 활용 지시 |
| 12-03 | `🃏 랭킹형` 탭 제거 → 6탭 복원 | 사용자가 내리라고 지시 |
| 12-04 | `daily_rankings` 신설 + 12-02·12-03 백필 | "Db저장해" — 날짜별·탭별 순위 이력이 필요 |
| 12-04 | **`🤖 AI 리얼일상` 카테고리 추가(크롤러 138시드)** — AI 생성 가상 인물의 쇼핑·요리·일상 브이로그·상황극. 30일·1만/2만·가입 1년·채널 1편·기존 탭 중복 0 조건으로 16편(국내 8:해외 8) 수록 | "그것도 넣어줘 ai로 만든 사람이 쇼핑도 하고 실제처럼 그런 영상 많던데" |
| 12-04 | **`괴담·공포·실화` 카테고리 추가(크롤러 138시드)** | "귀신이야기 무서운이야기 같은것도 카테고리 추가해죠 실화이야기 등" + "전설이야기 많잖아" |
| 12-04 | **API 사전 수집 `scripts/api_precollect.py` 도입** — 2시간마다 국내:해외 50:50 로테이션 `search.list` 최대 12회 + 미검증 후보 실측, 하루 14,400유닛 상한 | "수집이 너무 느려" / "api 거의 안쓰더라 미리 api 써서 찾는것도 넣어" |
| 12-04 | **`search.list`는 키당 100회/일 버킷으로 별도 관리** — 429를 만나면 그 키의 search만 중단하고 실측은 계속 | 2026-12-04 00:14 실행에서 두 키 모두 429 `'Search Queries'` 실측 |
| 12-04 | **`videos.card_json` 분석 완료 마킹(`analyzed_at`·`pass_status`·`reject_reason`·`analyzed_by`) 도입** | "지금 바로 한번 하고 2시간마다 하고" — Pickle 2시간 작업과 Claude Code의 중복 분석 방지 |

---

## 부록 A. 카드 1장을 만드는 순서 (실무)

1. `vid` 확정 → `https://i.ytimg.com/vi/{vid}/hqdefault.jpg` 썸네일을 **내려받아** 직접 읽는다.
2. API 값으로 `views, subs, ch_videos, joined, uploaded, sec, avg10`을 채운다.
3. `mult = round(views / avg10, 1)`.
4. `topic`을 2~3단어로 뽑는다(제목·설명란·태그에서).
5. `molim`을 정한다(같은 소재 국내 30일 편수).
6. 프레임 판독 결과로 통과/탈락을 확정한다(탈락이면 카드 만들지 않음).
7. §7.2 템플릿에 값을 넣고, `.whybox`·`.mkbox`·`.cmt`를 채운다.
8. `cards[]`에 메타+html을 넣고, `groups[cat].html`에 카드를 이어 붙인다.
9. 그룹 `count/long/short/ai`를 다시 센다.
10. `meta.total/long/short/ai/molim/non/na`를 다시 센다.
11. 중복 제거·50:50·채널 1편을 확인한다.

## 부록 B. 크롤러 138시드 (23분야 × 국내 3 + 해외 3)

| 분야 | 국내 시드 | 해외 시드 |
|---|---|---|
| 해외 반응·국뽕 | 해외반응 한국 · 일본반응 한국 · 외국인 반응 한국 | foreigner reaction Korea · why Korea is · Korean culture reaction |
| 사연 | 사이다 사연 오디오북 · 인생사연 감동사연 · 시댁 이혼 사연 | reddit revenge story · entitled boss story · heartwarming family story |
| 경제 | 경제 위기 전망 · 일본 1인 사업 부자 · 부동산 금리 폭락 | why economy collapsing · hidden billionaire business · financial crisis explained |
| 테크·AI·IT | AI 충격 최신 · AI 자동화 혁명 · 중국 신기술 IT | AI simulation experiment · new AI technology breakthrough · future tech documentary |
| 과학·우주 | 우주 미스터리 과학 · 보이저 블랙홀 우주 · 지구 멸망 과학 다큐 | space mystery documentary · what alien life look like · deep ocean science mystery |
| 역사 | 한국사 숨겨진 이야기 · 조선시대 미스터리 역사 · 세계사 충격 사건 | forgotten history documentary · ancient mystery uncovered · untold WW2 story |
| 미스테리 | 미제사건 미스테리 · 기묘한 이야기 실화 · 미스터리 수면용 몰아보기 | unsolved disappearance mystery · creepy true mystery documentary · declassified CIA mystery |
| 범죄·법 | 실제 사건 범죄 다큐 · 사이코패스 범죄 실화 · 법원 판결 충격 실화 | true crime bodycam · interrogation crime documentary · cold case solved |
| 건강·의학 | 건강 의학 의사 경고 · 혈관 신장 건강 신호 · 60세 이후 건강 습관 | doctor warns health signs · what happens to your body · hidden symptoms kidney heart |
| 다이어트·운동 | 다이어트 살빠지는 습관 · 근육 손실 없이 감량 · 뱃살 빼는 운동 원리 | lose weight without losing muscle · fat loss science animation · workout mistake explained |
| 자기계발·동기부여 | 인간관계 심리 대화습관 · 부자 되는 습관 마인드 · 자존감 심리학 조언 | psychology of quiet people · dark psychology habits · stoic philosophy life lessons |
| K-컬처·연예·스포츠 | 연예인 근황 사건 · 한국시리즈 프로야구 분석 · 아이돌 무대 비하인드 | K-pop reaction foreigner · Korean drama ending explained · football tactical breakdown |
| 여행 | 국내 온천 노천탕 여행 · 가성비 해외여행 추천 · 겨울 여행지 베스트 | first time in Korea travel · hidden places in Japan · solo travel unexplored country |
| 기업·브랜드 | 기업 망한 이유 브랜드 · 삼성 애플 전략 비교 · 재벌 기업 비하인드 | how company went bankrupt · business rise and fall · billion dollar brand story |
| 교육·공부법 | 내신 공부법 노트필기 · 영어 공부법 독학 · 수능 상위권 비법 | how to study effectively science · memory technique learn faster · math trick visual explained |
| 직장·커리어 | 직장인 퇴사 사이다 · 면접 합격 연봉 협상 · 부업 1인 수익화 | POV your boss firing · corporate layoff story · salary negotiation script |
| 중드(중국드라마쇼츠) | 중국드라마 쇼츠 요약 · 회장님 정체 반전 드라마 · 시골 청년 명의 드라마 | Chinese drama recap billionaire · CEO secret identity drama · short drama revenge recap |
| 운세 | 사주 관상 대박 운세 · 띠별 운세 2026년 · 타로 소름돋는 운세 | zodiac sign tarot reading · astrology December prediction · angel number destiny meaning |
| 생활·살림 | 생활 꿀팁 살림 노하우 · 겨울 난방비 절약 꿀팁 · 청소 정리 초간단 방법 | clever home hacks cleaning · save electricity winter tips · minimalist organization hacks |
| 동물 | 야생 동물 놀라운 순간 · 강아지 고양이 감동 실화 · 멸종위기 동물 다큐 | wild animal rescue story · rare nature wildlife documentary · smartest animal behavior |
| 영화·드라마 해설 | 영화 결말포함 요약 · 애니메이션 1시간 몰아보기 · AI 드라마 단편 영화 | movie recap sci-fi explained · anime lore story explained · AI short film cinematic |
| 괴담·공포·실화 | 무서운 이야기 실화 · 귀신 실화 괴담 · 전설 야담 도시전설 | scary true stories · creepy ghost stories · urban legends true stories |
| AI 리얼일상 | AI 브이로그 일상 · AI 사람 쇼핑 영상 · AI 생성 리얼 영상 | veo 3 ai vlog · ai generated human shopping · sora ai realistic daily life |

> 쇼츠는 별도 `sp=EgIYAQ` 시드 44개를 추가로 돌린다(2026-12-03 저녁 1,092편).

## 부록 C. 중복 제거 알고리즘

```js
// 우선순위: monster → vph → new5 → dash → tab1
// 1) 영상 ID 기준 중복 제거
// 2) 채널명 기준 중복 제거 (소문자·공백 제거)
// 3) 그룹 편수/롱폼·숏폼·AI 카운트 재계산, 빈 그룹 제거
// 4) 탭 배지(n-*)를 남은 편수로 갱신
```

- 현재 구현: `index.html`의 `dedupeTabs()` — `.gcard`의 `a.thumb` href에서 `vid`, `.chline b`에서 채널명을 뽑는다.
- **JSON 생성 단계에서도 같은 규칙으로 먼저 제거**해야 파일·DB·화면이 일치한다(§11 #7).

## 부록 D. 참고 문서(로컬)

- 벤치마크 실측: `reports/영상이지-실측-조건-근거표-2026-11-30.md`
- 25개 분야 실측: `reports/스튜디오-25카테고리-전수실측-분석-2026-12-02.md`
- 카드 분석 57편: `reports/57편-떡상이유-제작방식-2026-12-02.md`
- 저녁 회차 근거: `reports/유튜브-실측근거-2026-12-03-저녁.md`
- 프레임 판독 방법: `reports/랭킹형-전수검증-2026-12-03.md`
- 뿌리검색·설명란: `reports/트레이딩카드-뿌리검색-발굴-2026-12-03.md`
- 공유용 지시 프롬프트: `reports/유튜브-트렌드-보고서-지시프롬프트-공유용.md` (12-02 15:02 기준, VPH 탭 이전 판본)

---

### 마지막으로 — 이 시스템의 성패를 가르는 것

1. **프레임을 직접 본다.** 수치·제목·썸네일은 거짓말을 한다.
2. **숫자를 만들지 않는다.** 모르면 비워 두고, 다워니님께 묻는다.
3. **국내와 해외를 반반, 채널은 한 편씩, 탭은 겹치지 않게.**
4. **화면에는 데이터만, 설명은 채팅으로.**
5. **얼굴 없는 개인 크리에이터** — 이 한 줄이 모든 필터의 기준이다.
