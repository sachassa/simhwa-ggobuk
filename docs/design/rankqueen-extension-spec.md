# 랭퀸누님 크롬 확장프로그램 — 상세 설계서

> 작성: 2026-12-18 (KST) · Manifest V3 · 대상: 클로드코드 구현 + 웹스토어 심사 제출
> 짝 문서: `rankqueen-portal-spec.md`(포털), `storyboard.md`(화면 배치), `samples/extension-mockup.html`(시안)

---

## 0. 한 장 요약

| 항목 | 결정 |
|---|---|
| 이름 | 랭퀸누님 — 대리깡 라이브 알림 (스토어 표기) |
| **단일 목적** | "지금 켜져 있는 **등록 대리깡 채널**을 팝업 한 화면에서 확인하고 포털/유튜브로 이동한다" |
| 팝업 크기 | **380×540 px** (팝업은 800×600 이하 권장, 이 크기는 스크롤 없이 6~7행 노출) |
| 권한 | `storage`, `alarms` + `host_permissions`: `https://www.youtube.com/*`, 포털 도메인. `notifications`는 **사용자가 켤 때만** 런타임 요청 |
| 데이터 | `GET /api/live.json` (JSON만, 원격 JS 0) · 캐시 5분 · alarms 15분 |
| 광고 | **없음** — 확장 내부 배너·애드센스·제휴 링크 전부 금지(웹스토어 정책 + 심사 리스크) |
| 수집 | **없음** — 개인정보·설치 ID·통계 전송 없음. 찜 목록은 로컬 `storage`에만 |
| v1 범위 | 팝업(LIVE/찜) + 유튜브 시청 페이지 배지 + 설정 화면. 알림(브라우저 알림)은 v1.1 |

---

## 1. 사용자 시나리오 (심사용 "단일 목적" 서술의 근거)

1. 유튜브를 보다가 "지금 어떤 대리깡 방송이 켜져 있나" 확인하고 싶다 → 툴바 아이콘 클릭 → 팝업에 **지금 라이브 중인 등록 채널**이 뜬다.
2. 관심 채널을 찜해 두면 다음에 열었을 때 **찜 탭에서 라이브 여부**를 바로 본다.
3. 유튜브에서 등록 채널 영상을 보는 중이면 제목 아래 **작은 배지**로 "등록 채널 · 후기 보기"를 확인하고 포털로 넘어간다.

> 이 3개는 모두 **"등록 채널의 라이브 상태를 보여주고 포털로 보낸다"** 는 한 목적의 변형이다. 심사 답변도 이 문장으로 통일한다.

---

## 2. 아키텍처

```
┌─────────────────────────── Extension (MV3) ───────────────────────────┐
│  background.js (service worker)                                       │
│   ├ chrome.runtime.onInstalled  → 초기 fetch + alarm 등록              │
│   ├ chrome.alarms(15분)         → fetchLive() → storage.local 캐시     │
│   └ 메시지 핸들러: {type:'GET_STATE'} → 팝업/배지에 상태 반환           │
│                                                                       │
│  popup.html/js   380×540  ─ storage 캐시 읽기 → 목록 렌더              │
│  content-youtube.js       ─ 시청 페이지에서 채널ID 읽기 → 배지 주입     │
│  options.html             ─ 배지/알림 설정 (notifications는 켤 때 요청) │
└───────────────┬───────────────────────────────────────────────────────┘
                │ fetch (JSON only, 15분)
                ▼
   https://rankqueen.kr/api/live.json   ← 포털이 생성·캐시(5분)
```

- **원격 코드 없음**: 모든 JS는 zip 내부. 원격은 JSON 데이터만.
- **배지 주입은 Shadow DOM**: 유튜브 CSS와 충돌하지 않게 격리. 유튜브 DOM 구조 변경에 대비해 `MutationObserver` + 1초 재시도 3회, 실패 시 조용히 포기(콘솔 경고만).

---

## 3. `manifest.json` (그대로 사용)

```json
{
  "manifest_version": 3,
  "name": "랭퀸누님 — 대리깡 라이브 알림",
  "version": "1.0.0",
  "description": "등록된 국내 대리깡·랜덤박스 채널의 라이브 상태를 한 화면에서 확인하고 랭퀸누님 포털로 이동합니다.",
  "default_locale": "ko",
  "icons": { "16": "icons/16.png", "32": "icons/32.png", "48": "icons/48.png", "128": "icons/128.png" },
  "action": {
    "default_title": "랭퀸누님 — 지금 라이브",
    "default_popup": "popup.html",
    "default_icon": { "16": "icons/16.png", "32": "icons/32.png" }
  },
  "background": { "service_worker": "background.js", "type": "module" },
  "options_page": "options.html",
  "permissions": ["storage", "alarms"],
  "optional_permissions": ["notifications"],
  "host_permissions": [
    "https://www.youtube.com/*",
    "https://rankqueen.kr/*",
    "https://www.rankqueen.kr/*"
  ],
  "content_scripts": [
    {
      "matches": ["https://www.youtube.com/watch*"],
      "js": ["content-youtube.js"],
      "css": [],
      "run_at": "document_idle"
    }
  ],
  "web_accessible_resources": [],
  "minimum_chrome_version": "116"
}
```

- 포털 도메인은 **`rankqueen.kr`로 확정**(2026-12-18 결정 로그). apex·www 둘 다 허용하고, 테스트는 `rankqueen.pages.dev` 프리뷰 도메인을 임시로 추가해 진행한다(제출 전 제거).
- `activeTab`·`tabs`·`scripting` 은 쓰지 않는다(불필요 권한 = 심사 지연).
- `notifications`를 `permissions`가 아니라 `optional_permissions`에 둔 이유: 설치 시 권한 경고를 줄이고, 켤 때만 `chrome.permissions.request`로 요청.

---

## 4. 권한 사용 사유 (스토어 Privacy 탭에 그대로 입력)

| 권한 | 사유 문구(한/영) |
|---|---|
| `storage` | 찜한 채널 목록과 최근 라이브 캐시를 브라우저에 저장합니다. 서버로 보내지 않습니다. / Stores your favorite channels and a local cache of live status. Never sent to a server. |
| `alarms` | 15분마다 라이브 목록을 새로 받아 팝업을 열었을 때 최신 상태를 보여줍니다. / Refreshes the live list every 15 minutes so the popup shows current status. |
| `host youtube.com` | 시청 중인 채널이 등록 채널인지 확인해 제목 아래에 작은 배지를 표시합니다. / Detects whether the video you are watching belongs to a registered channel to show a small badge. |
| `host rankqueen.kr` | `live.json` 데이터만 내려받습니다. / Fetches the public live.json data file only. |
| `notifications`(선택) | 사용자가 켠 경우에만, 찜한 채널이 라이브를 시작하면 알림을 보냅니다. / Optional: notifies when a favorite channel goes live. |

> 데이터 수집 항목: **없음**. "Does this item collect user data?" → **No**. 찜 목록은 기기 로컬에만 있고 전송되지 않는다.

---

## 5. 데이터 계약

### 5-1. 요청
```js
fetch('https://rankqueen.kr/api/live.json', { cache: 'no-cache' })
// 응답: 200 JSON, Cache-Control: max-age=300, gzip
// 확장은 if-none-match/etag 사용 가능. 실패 시 기존 캐시 유지 + stale 표시
```

### 5-2. 저장 스키마 (`chrome.storage.local`)
```js
{
  "cache": {
    "updated_at": "2026-12-18T05:00:00+09:00",
    "channels": [ { "id": "UC...", "name": "TCG-LIVE", "cat": "TCG-원피스", "type": "오리파",
                    "subs": 13600, "live": true, "last_live": "2026-12-17",
                    "url": "https://www.youtube.com/channel/UC...", "badge": "green" } ]
  },
  "favorites": ["UCy5Gl6lQpZckyNzWTTSTS-g", "UCUmet76Q-sAEkTwBwEOn8sg"],
  "settings": { "badgeOnWatch": true, "notifyLive": false, "badgeDismissed": ["UC..."] }
}
```
- 용량: 183채널 JSON ≈ 40KB (압축 전) → `storage.local` 10MB 한도에 여유.
- `favorites`는 최대 200개. 초과 시 안내(`찜은 200개까지`).
- **동기화하지 않는다**(`storage.sync` 미사용) — 구글 계정에 데이터가 올라가는 것을 피하고, 권한 설명도 단순해진다.

---

## 6. 팝업 화면 명세 (380×540)

```
┌──────────────────────────────── 380 ────────────────────────────────┐
│ H 56  [👑 랭퀸누님]            ● LIVE 123   ⚙                      │
│ T 44  [ 지금 라이브 123 ] [ 찜한 채널 2 ]                            │
│ F 56  [전체][TCG][아트토이][쿠지][스포츠]… (가로 스크롤 칩)           │
│ ───────────────────────────────────────────────────────────────── │
│ R 72  ● TCG-LIVE            TCG-원피스 · 오리파        [찜♥]        │
│       구독자 1.4만 · 라이브 12/17                                    │
│ R 72  ● 베베픽              아트토이 · 뽑기·가챠        [찜♡]        │
│ R 72  ● 춘장덕후            TCG-기타 · 언박싱·개봉      [찜♡]        │
│ ...  (스크롤 영역: 540 - 56 - 44 - 56 - 64(푸터) = 320px ≈ 4.4행)    │
│ ───────────────────────────────────────────────────────────────── │
│ F 64  [ 랭퀸누님 포털에서 전체 보기 ↗ ]      업데이트 3분 전          │
└──────────────────────────────────────────────────────────────────────┘
```

| 영역 | 규격 | 내용·동작 |
|---|---|---|
| H 헤더 | 56px, 배경 #0B0F19 | 로고(24px) + `랭퀸누님` + LIVE 카운터(빨강 점 + `123`) + ⚙(설정) |
| T 탭 | 44px, 2탭 | `지금 라이브 {n}` / `찜한 채널 {n}`. 활성 탭 하단 2px 골드 라인. 탭 상태는 `storage`에 기억 |
| F 필터 | 56px | 장르 칩 6~7개(전체·TCG·아트토이·쿠지·스포츠·굿즈·더보기). `더보기`는 옵션 페이지가 아닌 **팝업 내 확장 목록** |
| 행 | 72px | 좌 `●`(LIVE 빨강 / 회색 점) → 채널명 15px/700 → `장르 · 유형` 12px → `구독자 {t} · 라이브 {M/D}` 12px → 우측 찜 하트. **행 클릭 = 유튜브 채널 새 탭** |
| 스크롤 | overflow-y | 6개 초과 시 스크롤. 스크롤바 얇게(4px) |
| 푸터 | 64px, 상단 보더 | 기본 CTA `랭퀸누님 포털에서 전체 보기 ↗`(골드 버튼) + `업데이트 {n}분 전` / 실패 시 `업데이트 실패 · 다시 시도` |

**상태별 화면**

| 상태 | 표시 |
|---|---|
| 로딩(캐시 없음) | 행 3개 스켈레톤 + 푸터 `불러오는 중…` |
| 캐시만 있음(오프라인) | 목록 그대로 + 푸터 `업데이트 실패 · {hh:mm} 기준` |
| 라이브 0개 | `지금 확인된 라이브가 없습니다` + `최근 방송한 채널 보기`(찜/최근 탭으로) — 스트립을 비우지 않는다 |
| 찜 0개 | `찜한 채널이 없습니다` + `포털에서 찜하기` + 라이브 탭 이동 버튼 |
| 찜한 채널이 모두 오프라인 | 목록 유지, `●` 대신 `최근 라이브 {M/D}` 회색 |
| 첫 설치 | 라이브 탭 + 1회성 안내 1줄: `유튜브에서 등록 채널을 보면 제목 아래 배지가 표시됩니다` |

- **광고·배너·제휴 링크 없음.** 포털 이동 버튼도 "포털로 보내는 창구" 하나뿐(사용자 지시: 확장 안에는 배너를 넣지 않고 통합포털 연결만).

---

## 7. 유튜브 시청 페이지 배지 (`content-youtube.js`)

### 7-1. 표시 조건
| 조건 | 결과 |
|---|---|
| 시청 페이지의 채널ID가 등록 목록에 있음 + 설정 `badgeOnWatch=true` + 해당 채널에서 닫은 적 없음 | 배지 표시 |
| 등록 채널 아님 | **표시하지 않음**(미등록 채널에 "제보" 유도는 v1.2 옵션, 기본 OFF) |
| 설정 OFF / 닫음 목록에 있음 | 표시하지 않음 |

### 7-2. 위치·모양
- 삽입 지점: 채널명·구독 버튼 줄(`ytd-watch-metadata #owner`) **바로 아래**, 폭은 메타데이터 컬럼과 같게.
- 알약형 1줄, 높이 36px, radius 18px, 배경 `rgba(11,15,25,.9)`, 테두리 `#2A3244`:
  `👑 랭퀸누님 등록 채널 · 🟢 검수 완료 · 후기/정보 보기 ↗` + 우측 `×`
- 클릭: 포털 `/channel/{slug}?utm=ext-badge` 새 탭. `×` 클릭: 그 채널을 `settings.badgeDismissed`에 추가(영구).
- **본문·플레이어·추천 영상 영역은 건드리지 않는다.** DOM은 Shadow DOM 1개 노드만 추가.
- 다크/라이트 테마: `prefers-color-scheme` 대응(라이트에서는 배경 `#FFFFFF` + 테두리 `#E5E7EB`).

### 7-3. 안전 장치
- 채널ID 추출: `#owner a[href*="/channel/"]` → 없으면 `#owner a[href*="/@"]` 핸들로 매핑 → 둘 다 없으면 중단.
- SPA 이동 대응: `yt-navigate-finish` 이벤트 + 1초 폴링 3회. 중복 주입 방지(`id="rqn-badge"` 존재 확인).
- 유튜브 DOM 변경으로 30일 연속 주입 실패 시(로컬 카운터) 배지를 자동 비활성화하고 팝업에 1회 안내. → 심사·사용자 모두에게 안전.

---

## 8. 옵션(설정) 화면

| 항목 | 기본 | 설명 |
|---|---|---|
| 유튜브에서 배지 표시 | ON | 끄면 시청 페이지에 아무것도 주입하지 않음 |
| 찜한 채널 라이브 알림 | OFF | 켤 때 `chrome.permissions.request({permissions:['notifications']})`. 켠 뒤: 15분 주기 확인에서 찜 채널이 `live:false→true`로 바뀌면 알림 1회, **하루 최대 3건**, 22:00~08:00 무음 |
| 알림 시간대 | 08:00~22:00 | 시간 입력 2개 |
| 찜 목록 초기화 / 캐시 비우기 | — | 확인 다이얼로그 |
| 데이터 안내 | — | `수집하는 개인정보 없음 · 찜 목록은 이 브라우저에만 저장` |

---

## 9. 파일 구조·아이콘·빌드

```
extension/
├── manifest.json
├── background.js          # fetch, alarm, 메시지
├── popup.html / popup.js / popup.css
├── options.html / options.js
├── content-youtube.js
├── _locales/ko/messages.json
├── icons/16.png 32.png 48.png 128.png
└── shared/ (theme.css, util.js)
```
- 아이콘: 128×128 기준, 골드 왕관 + 카드 모티프, 투명 배경. 16px에서 왕관 실루엣이 뭉개지지 않는 단순형.
- 빌드: 의존성 없는 바닐라 JS(번들러 없음) → zip 루트에 `manifest.json`이 오도록 `cd extension && zip -r ../rankqueen-ext-1.0.0.zip .`
- 코드 난독화·minify 금지(심사 기준), 주석 유지.

---

## 10. 스토어 등록 자료

| 항목 | 내용 |
|---|---|
| 이름 | `랭퀸누님 — 대리깡 라이브 알림` (45자 이내) |
| 짧은 설명(132자) | `등록된 국내 대리깡·랜덤박스 채널이 지금 라이브인지 한 화면에서 확인합니다. 찜한 채널과 유튜브 시청 중 배지로 바로 이동하세요. 판매·결제 기능은 없습니다.` |
| 카테고리 | 생산성(Productivity) — 엔터테인먼트보다 심사가 단순 |
| 스크린샷 5장 | 1280×800: ① 팝업 LIVE ② 팝업 찜 ③ 유튜브 배지 ④ 설정 ⑤ 포털 연결 안내 |
| 단일 목적 문구 | §0의 한 문장 그대로 |
| 개인정보 | 수집 없음 / 판매 없음 / 목적 외 사용 없음 (3항목 모두 No) |
| 등록 비용 | $5 일회성, 개발자 계정 2단계 인증 필수, 신규 계정 최대 2개 항목 |

**거절 방지 체크리스트** (심사 기준 대응)
- [x] 단일 목적 1문장으로 설명 가능
- [x] 최소 권한(`storage`,`alarms`) + optional notifications
- [x] 원격 JS 없음 / 난독화 없음
- [x] 설명·스크린샷이 실제 동작과 일치(광고·부가 기능 없음)
- [x] 키워드 스팸 없음(설명에 유사 키워드 반복 금지)
- [x] 유튜브 페이지 개조는 **정보 표시 1줄**에 한정(플레이어·광고·추천 영역 미변경)
- [x] 사용자가 배지를 끌 수 있음

---

## 11. 확정 필요

| # | 결정 | 추천 | 이유 |
|---|---|---|---|
| 1 | 도메인 구입처 | 호스팅케이알·카페24·가비아 중 선택(도메인 자체는 `rankqueen.kr` 확정) | 확장 제출 후 도메인 변경은 재심사. 구입처 비교는 `docs/DECISIONS_RANKQUEEN.md` §2 |
| 2 | 배지 표시 기본값 | **ON** | 이 확장의 존재 이유가 유튜브에서의 발견. 단, 끄기·닫기를 쉽게 |
| 3 | 라이브 알림(v1.1) 포함 여부 | **v1.1로 분리** | `notifications` 권한과 알림 피로가 심사·평점 리스크. 먼저 팝업+배지로 평점 확보 |
| 4 | 미등록 채널 "제보" 버튼 | **v1.2, 기본 OFF** | 단일 목적 심사를 흐리는 요소. DB 확장은 포털 쪽 제보 폼으로 먼저 |
| 5 | 찜 200개 상한 | 유지 | 로컬 저장·렌더 부담과 UI 한계 |
