# 랭퀸누님 (`rankqueen.kr`) CSS 디자인 시스템 & 프론트 구현 명세

> 작성일: 2026-12-18
> 기준 원본: `docs/design/portal-mockup.html` (v2, 커밋 `d805fc8`)
> 목적: 클로드코드가 React / Next.js / Tailwind 또는 순수 CSS로 실제 프론트엔드를 구현할 때 **색상·폰트·레이아웃·반응형·컴포넌트 규격**을 그대로 참조하는 기준 문서.

---

## 1. 디자인 토큰 (`:root` CSS Variables)

### 1-1. 브랜드 & 포인트 컬러 (밝은 팝 핑크/퍼플 톤)
```css
:root {
  /* Primary Brand */
  --pink: #FF2E88;
  --pink-d: #E51277;      /* 호버 · 텍스트 강조 */
  --pink-t: #FFF0F7;      /* 옅은 핑크 배경(칩/배지) */
  --pink-l: #FFD9EC;      /* 핑크 보더 */

  --purple: #8B3DFF;
  --purple-d: #6D28D9;
  --purple-t: #F5EFFF;    /* 옅은 퍼플 배경 */
  --purple-l: #E6DBFF;    /* 퍼플 보더 */

  /* Semantic & Accent */
  --coral: #FF6B6B;       /* 하락 · 경고 */
  --gold: #FFB020;        /* 공식 인증 · 왕관 포인트 */
  --mint: #22C7A9;        /* 상승 · 영업중 · 정상 */

  /* Text & Neutral */
  --ink: #1D1130;         /* 기본 본문(딥 퍼플 블랙) */
  --ink2: #5B4E70;        /* 보조 텍스트 */
  --ink3: #94879F;        /* 캡션 · 메타 */
  --line: #F4E2EE;        /* 카드 기본 보더 */
  --line2: #EEE5F8;       /* 입력창 · 보조 보더 */

  /* Elevation & Radius */
  --sh: 0 6px 20px rgba(168, 38, 124, .07);
  --sh2: 0 10px 30px rgba(140, 50, 180, .12);
  --r: 18px;              /* 기본 카드 라운드 */
}
```

### 1-2. 핵심 그라데이션 프리셋
- **메인 버튼 / 활성 메뉴 / 상단 리본**: `linear-gradient(135deg, #FF2E88, #A63BFF)` 또는 `linear-gradient(90deg, #FF2E88, #A63BFF 55%, #8B3DFF)`
- **히어로 배경**:
  ```css
  background:
    radial-gradient(760px 380px at 82% 30%, #FFE3F4 0%, rgba(255,227,244,0) 68%),
    radial-gradient(700px 420px at 12% 110%, #EDE2FF 0%, rgba(237,226,255,0) 70%),
    linear-gradient(180deg, #FFF7FC 0%, #FBF3FF 55%, #FFFFFF 100%);
  /* 도트 패턴 오버레이: radial-gradient(rgba(197,120,190,.22) 1.4px, transparent 1.4px), size 19px 19px */
  ```
- **상단 배너(`AD`) 배경**: `linear-gradient(100deg, #FFF3FA 0%, #F7EFFF 48%, #EEF6FF 100%)`

---

## 2. 타이포그래피 & 기본 리셋

- **타이틀/숫자 KPI/섹션 헤더**: `'DoHyeon', sans-serif` (weight `400`, 자간 `-0.02em ~ -0.035em`)
  - 히어로 `h1`: `46px` (모바일 `27px`, `line-height: 1.22`)
  - 섹션 `h2`: `20px` (모바일 `16px`)
  - KPI 숫자: `19px ~ 20px`
- **본문/UI**: `'NanumG' ('NanumGothic'), 'Noto Sans KR', sans-serif` (기본 `700`, 강조 `800`, `14px`, `line-height: 1.45`, `word-break: keep-all`)
- **로고 자산**:
  - 헤더·푸터 가로형: `docs/assets/rankqueen/rankqueen_final_logo_jua.png` (PC `height: 44px`, 모바일 `38px`)
  - SNS/원형 프로필: `docs/assets/rankqueen/rankqueen_sns_profile_a.png`

---

## 3. 레이아웃 컨테이너 & 반응형 브레이크포인트

| 구간 | 조건 | `.wrap` 너비 / 패딩 | 그리드 변화 |
|---|---|---|---|
| **데스크톱 (Wide)** | `> 1300px` | `width: 1240px; margin: 0 auto` | 2컬럼(`minmax(0,1fr) 372px`), 샵 4열, 라이브 4열 |
| **중간 (Laptop)** | `<= 1300px` | `width: 100%; padding: 0 18px` | 좌우 여백 유동 |
| **태블릿** | `<= 1080px` | 동일 | 홈/커뮤니티/도감 1열(`minmax(0,1fr)`), 라이브 2열, 샵 3열, 지도 `340px 1fr` |
| **모바일** | `<= 760px` | `padding: 0 14px` (`body` 하단 `padding-bottom: 66px`) | **상단 `.gnav` 숨김 → 하단 고정 7탭바(`.tabbar`) 노출**, 샵 2열, 라이브 2열, 장르 2열, 편성표 세로 리스트 변환 |

> **모바일 390px 가로 스크롤 0 규칙**: 모든 그리드 자식에 `min-width: 0` 또는 `minmax(0, 1fr)`을 필수 적용하여 긴 텍스트나 배지가 `390px` 뷰포트를 뚫지 않게 한다.

---

## 4. 공통 헤더 & 모바일 하단 7탭바

1. **상단 스티키 헤더 (`.site-head`)**:
   - `position: sticky; top: 0; z-index: 60; height: 64px` (모바일 `56px`), 하단에 `2px` 핑크-퍼플 그라데이션 라인(`:after`).
   - 7대 메뉴(`.gnav a`): `홈 · 🏆 랭킹 · 🔴 라이브·편성표 · 📖 도감·시세 · 📍 매장지도 · 🛍️ 온라인 샵 · 💬 커뮤니티`
   - 활성 메뉴(`.on`): `linear-gradient(135deg, var(--pink), var(--purple))` + `box-shadow: 0 4px 12px rgba(255,46,136,.28)`.
2. **모바일 하단 고정 7탭바 (`.tabbar`, `<= 760px`)**:
   - `display: grid; grid-template-columns: repeat(7, 1fr); position: fixed; bottom: 0; left: 0; right: 0; z-index: 80`
   - `padding: 6px 2px calc(6px + env(safe-area-inset-bottom))` (노치/홈바 대응)
   - 아이콘 `18px` + 라벨 `8.5px` (`letter-spacing: -0.04em`), 활성 시 `color: var(--pink-d); font-weight: 800`.

---

## 5. 핵심 컴포넌트 CSS 규격

### 5-1. 카드 & 섹션
- `.card`: `background: #fff; border: 1px solid var(--line); border-radius: 18px; box-shadow: var(--sh)` (`pad`: `16px 18px`, 모바일 `13px`)
- **썸네일 파스텔 그라데이션 6종 (`.t1 ~ .t6`)**:
  - `.t1` `#FFD3E7 → #E9D4FF` / `.t2` `#FFE0D6 → #FFD6EC` / `.t3` `#D9E8FF → #E4D6FF`
  - `.t4` `#D8F5EC → #DFF0FF` / `.t5` `#FFF0C9 → #FFE0D9` / `.t6` `#EADBFF → #D9E4FF`

### 5-2. 배지 시스템 (상태 · 등급 · 광고)
- **광고 배지 (`.adtag`)**: `background: #FFE9A8; color: #8A6B00; border: 1px solid #FFD876; font-size: 9.5px; border-radius: 5px; padding: 2px 5px`
- **파트너 공식 배지**: `background: var(--pink); color: #fff` (`파트너`) + 골드 체크 (`✓ 공식`, `#FFF6D6` / `#B45309`)
- **ON AIR 실시간 배지 (`.on-air-badge`)**:
  - 핑크-레드 강조 배경 + 흰 글씨 + 빨간 점(`.live-dot`) 펄스 애니메이션 (`box-shadow: 0 0 0 4px rgba(255,46,136,.22)`)
  - 편성표 내 현재 방송 블록: 진한 핑크 그라데이션 + `2px solid #FF2E88` + 글로우 + 현재 시각(`21:10` 등) 세로 타임라인
- **회원등급 배지 (`Lv.1 ~ Lv.5`)**:
  - `Lv.1`(연녹 `#ECFDF5`/`#047857`), `Lv.2`(스카이 `#EFF6FF`/`#1D4ED8`), `Lv.3`(골드 `#FFFBEB`/`#B45309`), `Lv.4`(코랄 `#FFF1F2`/`#BE123C`), `Lv.5`(퍼플 `#F5EFFF`/`#6D28D9`)

### 5-3. 광고 슬롯 규격
- **상단 고정 배너 (`.ad-lead`)**: PC `1240×110` (`height: 104px`, `border-radius: 16px`) / 모바일 `320×100` (`height: 88px`)
- **피드 중간 네이티브 광고 (`.native-ad`)**: `border: 1px dashed #DCC9EE; background: #FCF9FF; border-radius: 12px` (리스트 3~4번째 항목 사이 자연 삽입)
- **사이드 배너**: PC 우측 `300×250`

### 5-4. 특수 페이지 레이아웃
1. **📍 매장지도 (`.map-shell`)**:
   - PC `grid-template-columns: 390px 1fr` (태블릿 `340px 1fr`, 모바일 `1fr` 세로 스택)
   - 좌측: 검색창 + 필터 칩 + `AD` 추천 매장 카드 + 일반 매장 리스트
   - 우측: 지도 캔버스(`border-radius: 18px`) + 핀(`position: absolute`) + 핀 우측 오프셋 팝업(다른 핀을 가리지 않도록 배치)
2. **🛍️ 온라인 샵 (`.prod-grid`)**:
   - PC 4열 (`repeat(4, minmax(0,1fr))`, `gap: 14px`) / 태블릿 3열 / 모바일 2열 (`gap: 10px`)
   - 상단 "직접 결제 없음 · 아웃링크" 고지 박스(`.shop-notice`) + 상단 추천 `AD` 3열 배너 + 하단 `외부 쇼핑몰 보러가기 ↗` 버튼
3. **🔴 라이브·편성표 타임라인 (`.sched-grid`)**:
   - PC: 30분 단위 컬럼 그리드 (시간 헤더는 2칸 `span 2`로 1시간씩 표기) + `지금 시각` 세로선
   - 모바일(`<= 760px`): JS/컴포넌트로 동일 데이터를 **채널별 세로 카드 목록(`#schedM`)**으로 전환하여 텍스트 잘림 방지
4. **💬 커뮤니티 (`.cm-wrap`)**:
   - PC 2열(`minmax(0,1fr) 340px`): 좌측(장터 선입금 주의 배너 + 인기글 + 득템/폭망 갤러리 + 파트너 공식 답글 + 장터), 우측(회원등급표 + 사기/가품 주의보 검색 + 주간 후기왕 + 파트너 되기 CTA)

---

## 6. 구현 시 참고 파일
- 살아 있는 전체 CSS + HTML 구조: `docs/design/portal-mockup.html`
- 캡처 기준 스크립트: `docs/design/shoot_v2.py`
- 커뮤니티·회원등급·장터·광고 정책: `docs/design/rankqueen-community-ops.md`
