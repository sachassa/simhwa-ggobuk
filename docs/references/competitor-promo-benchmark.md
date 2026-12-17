# 경쟁사 홍보·배너·유튜브 광고 벤치마크

- 수집일: 2026-12-17 (목) 21:55~22:05 KST
- 수집자: Pickle (다워니님 지시 "다른 사이트 광고 홍보 자료 이미지 등 수집해서 깃에 넣어줘" + "유튜브광고도 찾아서 넣어줘")
- 대상: 국내 대리깡·브레이크·카드 커뮤니티 5곳 + 해외 라이브커머스·디렉토리 4곳 + 유튜브 광고/프로모션 실측
- 이미지: `docs/references/images/` 총 36장 (사이트 화면 캡처 15, 브랜드 og 이미지 6, 쪼팩 오리파 썸네일 5, 유튜브 썸네일 10)

## 0. 수집 방법과 한계 (사실 그대로)

| 항목 | 내용 |
|---|---|
| 페이지 캡처 | 원격 브라우저(Chrome, 데스크톱 뷰포트)로 직접 접속해 화면 캡처. 히어로·이벤트·신뢰 섹션 등 실제 렌더링된 화면 |
| 카피 추출 | 캡처 시점의 DOM 텍스트 + 사이트 HTML 원문 대조 |
| 모바일 뷰포트 캡처 | **미수집**. 캡처 도중 원격 브라우저 세션의 사용 크레딧이 소진되어 뷰포트 전환이 불가했음. 모바일 화면이 필요한 항목은 1회 재캡처 필요 |
| 유료 광고 확인 | Google 광고 투명성 센터(`adstransparency.google.com`)에서 실제 게재 중인 광고 확인. 브라우저 크레딧 소진 이후 추가 광고주 조회는 못 함(아래 4-3 참고) |
| 수치(재구매율·완판 수 등) | 사이트가 실시간으로 갱신하는 카운터. 캡처 시점 값이며 시간이 지나면 달라짐 |

---

## 1. 국내 5곳 실측

### 1-1. 와이스 WYYYES — `https://wyyyes.com/`
> 캡처: `images/wyyyes_landing_desktop.png`, `images/wyyyes_yearend_event_desktop.png`, `images/og_wyyyes_kr.jpg`

| 항목 | 실측 내용 |
|---|---|
| 정체성 문구 | "포켓몬카드 라이브 커뮤니티 / 와이스: WYYYES" |
| 페이지 구조 | 웹은 **앱 다운로드 랜딩**(좌: QR + Google Play·App Store 배지 + IG·X·YouTube 아이콘 + "와이스 딜러 스퀘어 바로가기", 우: 앱 화면을 그대로 옮긴 피드) |
| 상단 프로모 배너 | "연말특집 레벨업 챌린지 · 마감 D-14" (12.16~12.31) |
| 이벤트 헤드라인 | "2026 연말특집 이벤트 **LEVEL UP 챌린지**" / "상품 구매로 레벨 업 하고 응모권을 모아보세요!" |
| 리워드 구조 | Lv.1 1장(10만원) → Lv.2 5장(50만원) → Lv.3 10장(100만원) → Lv.4 20장(200만원) → Lv.5 50장(500만원), 하단 고정 CTA **"상품 응모하기"**(빨강) |
| 판매자 유입 | 메인 하단 "와이스 딜러 스퀘어 바로가기" → 실제로는 로그인 페이지(`dealer-square.wyyyes.com/login`)로 연결. 셀러 모집 카피는 로그인 뒤에 있어 비로그인 상태로는 확인 못 함 |
| 피드 카피 패턴 | 방송 제목이 곧 광고 — "0원 경매", "등카 무나", "실템 레스고", "회수율 1등", "프로모 규 뽑기", "32명 시청" 같은 인원 표기 |
| 신뢰 소구 | 별도 정품·안전 섹션 없음. **거래 규모·동시 시청자 수·랭크 배지(👑/🏆/🔰)** 가 신뢰 장치 역할 |
| og 이미지 | 카드 12장을 부채꼴로 깐 1600×800 카드 콜라주 + WYYYES 로고 |

**배울 점**: 이벤트를 "레벨=구매액, 보상=응모권"으로 단순화해 한 화면에 다 보여줌. 문장형 설명 없이 표(table) 형태로 Lv.1~5를 깔아 모바일에서 한눈에 읽힘.

### 1-2. 올댓라이브 — `https://allthatlive.com/`
> 캡처: `images/allthatlive_home_desktop.png`, `images/allthatlive_hero_banner2.png`, `images/og_allthatlive.jpg`

| 항목 | 실측 내용 |
|---|---|
| 타이틀 | "올댓라이브 — 전 세계 라이브, 한 번에" |
| 히어로 배너 1/9 | **"계정은 날아가도, 손님은 남게"** — 틱톡 셀러 이사 센터 / 서브 "입점비·월 이용료 0원 · 내 가게 무료로 만들기" |
| 히어로 배너 2/9 | **"올댓 "찐" 라이브"** (찐에 주황 브러시 강조) / 서브 "유튜브 없이, 폰 하나로 라이브" · "올댓 찐 라이브 · 홈에 뜨고 단골에게 알림이 가요" |
| 라이브 지표 | 상단에 "라이브 475 · 6.7만명 보는 중" 실시간 카운터 |
| 판매 유도 | 브랜드관 상품마다 "보러 가기 ›" / **"나도 이 상품 팔기 ›"** 두 버튼을 나란히 — 구매자와 셀러를 같은 카드에서 동시에 잡음 |
| 광고 상품 | "AD · 광고 문의 / **이 자리에 우리 가게를 띄워 보세요** / 홈 맨 위 배너 광고 · 방송 중 상단 고정 / 광고 알아보기 ›" |
| 앱 유입 | "특가 방송, 시작하자마자 알림 받기 / 찜한 셀러 방송 알림 · 주문·배송 조회까지 앱 하나로 · 무료" |
| 유입 동선 | 상단 탭 8개(추천 · 라이브 · 쇼핑 · 1분 쇼핑 · 라이프 · 브랜드관 · 편성표 · 랭킹) + "방송인 센터" / "틱톡 셀러 이사 센터" |

**배울 점**: "0원"과 "손님은 남게" 같은 **손실 회피 + 무료** 조합. 배너를 9장 자동 회전시켜 한 자리에서 셀러·시청자·광고주 메시지를 번갈아 노출.

### 1-3. 쪼팩 ZZOPACK — `https://zzopack.com/`
> 캡처: `images/zzopack_home_desktop.png`, `images/og_zzopack.png`, 오리파 썸네일 5장(`images/zzopack_gacha_*.jpg`)

| 항목 | 실측 내용 |
|---|---|
| 타이틀 | "ZZOPACK · 포켓몬·원피스 카드 시세 도감 · 오리진팩 · 박스 브레이크" |
| 최상단 티커 | "● LIVE 지금 방송 중이에요 · 같이 보기 ›" (검정 띠) |
| 신뢰 숫자 4칸 | 캡처 시점 **70% 재구매 손님 / 16판 완판 / 6,517장 열린 카드 / 1장 실물 인증** |
| 판매 섹션 | "LIVE STORE 오늘 라이브 판매 팩" — 팩별 가격 + **"남은 4개·10개·19개"** 잔여 수량 노출 |
| 오리파 배너 | "LIVE ORIPA 온라인 라이브 메인 오리파" — 금장 카드 라인업에 **"LAST ONE"** 배지 |
| 오리파 네이밍(실제 상품명) | 「고흐 피카츄를 잡아라!」 / 「피카츄 미술관을 털어라!」 / 「보스 피카츄를 5천 원에 납치하라!」 / 「망가 7장을 털어라!」 — 전부 **동사형 사극체** |
| TRUST 섹션 | "안심하고 열 수 있게" 3항목: ① 입금 확인 뒤에 열어요 ② 획득한 카드는 보관함에 ③ 궁금하면 고객센터 |
| HOW TO | 3단계: 뽑기 티켓 구매 → 쪼이기 직접 열기 → 보관함·배송 |
| 커뮤니티 장치 | 매일 출석 최대 1,000P, 친구 초대 3,000P씩, MY DEX(도감), MEMBERSHIP(살수록 등급↑) |
| 법적 고지 | "오리진 피규어·오리진팩은 **만 19세 이상**만 살 수 있고, 결제가 확인되는 순간 결과가 정해져서 티켓을 열기 전이라도 **단순 변심으로는 취소·환불이 되지 않아요**" |

**배울 점**: 이 화면 하나가 사실상 「뽑기 포털」의 표준 템플릿. ① 상단 LIVE 띠 ② 숫자 4칸 ③ 잔여 수량 ④ LAST ONE ⑤ TRUST 3줄 ⑥ 3단계 안내 ⑦ 19세·환불 고지. 이 순서를 그대로 참고할 만함.

### 1-4. TCG-LIVE — `https://tcglive.kr/`
> 캡처: `images/tcglive_home_desktop.png`, `images/og_tcglive.webp`

| 항목 | 실측 내용 |
|---|---|
| 상단 띠 | "LIVE 방송 매일 19:00 ~ 익일 09:00 · YouTube 채널 바로가기 →" |
| H1 | **"매일 라이브로 뜯는 / 카톤브레이크 & 팩 오프닝"** |
| 서브 | "포켓몬 · 원피스 일본판 / 북미판 **정품** 박스와 팩을 구매하고, 라이브 방송에서 직접 개봉 결과를 확인하세요." |
| CTA | "상품 보러가기" / "등급별 DROP" |
| 회원 등급 | 일반 · VIP · VIP2 · VIP3 · VIP4 드롭 (높은 등급은 아래 등급도 구매 가능) — 누적 100만원 결제 즉시 VIP 자동 승급 |
| 개봉 투명성 | "라이브 개봉 상품은 결제 후 방송에서 순서대로 개봉됩니다" / "내 주문 개봉 현황 — 송출 프로그램에서 [완료]를 누르면 바로 여기에 표시됩니다" |
| 이전 안내 | "새 TCG-LIVE 자사몰로 이전했습니다. 기존 회원은 가입 휴대폰번호로 비밀번호만 새로 설정하면 적립금·주문내역·등급 그대로" — 마이그레이션 공지가 히어로급으로 노출 |

**배울 점**: "정품"과 "개봉 순서 공개"를 헤드라인 바로 아래에 붙여 신뢰를 먼저 세움. 등급제로 재구매를 유도.

### 1-5. 포카맵 POKAMAP — `https://pokamap.shop/`
> 캡처: `images/pokamap_map_desktop.png`, `images/pokamap_app_launch_popup.png`, `images/og_pokamap.jpg`

| 항목 | 실측 내용 |
|---|---|
| 포지션 | 판매 사이트가 아니라 **위치 색인 · 디렉토리** (지도 중심) |
| 규모 소구 | "전국 **8,674곳**의 포켓몬 카드 자판기·카드샵·문구점" (카드샵 51 / 자판기 147 / 문구점 8,476) |
| 카테고리 | 카드샵 · 자판기 · 마트 · 문구점 · 팝업 이벤트 |
| 커뮤니티 | "포카톡 66건" (입고·제보·후기), "포카트레이드 카드 시세" 링크, "이마트24 재고 조회"(NEW) |
| 무료 소구 | "별도 가입 없이 누구나 무료로 사용 가능" / "컬렉터가 직접 제보" |
| 앱 유입 팝업 | "POKA 앱 출시 — 웹보다 위치 정확도 향상, 빠른 재고 확인, 손쉬운 사용" + App Store / Google Play |
| 수익 구조 | 쿠팡 파트너스 광고 + 카드샵 입점 신청 배너 + AdSense(사이트 소스에 광고 게이트 스크립트 확인) |

**배울 점**: 트래픽을 모으는 **디렉토리형 진입점**의 완성형. 랭퀸누님 포털의 "채널 목록" 탭이 이 구조(필터 + 지도/카드 + 커뮤니티 + 무료)를 그대로 쓸 수 있음.

---

## 2. 해외 4곳 실측

### 2-1. Whatnot — `https://www.whatnot.com/`
> 캡처: `images/whatnot_home_desktop.png`

| 항목 | 실측 |
|---|---|
| H1 | **"The Live Shopping Marketplace"** / "Shop, sell, and connect around the things you love." |
| 섹션 카피 3개 | "Join In the Fun" — "Take part in fast-paced auctions, incredible flash sales, live show giveaways, and so much more." / "We've Got It All" — "Search our marketplace to find the exact product you're looking for" / "Find Incredible Deals on Name Brands" — "From the brands you love, to hard-to-find specialty products." |
| CTA | Become a Seller · Log in · Sign up · **Download Whatnot**(전 섹션 QR 반복) · How it works |
| 유입 동선 | 웹은 소개용, 실제 구매는 앱. 모든 섹션 끝에 QR을 반복 배치 |
| 판매자 모집 | 상단 고정 "Become a Seller" (국내 사이트에는 없는 1등 메뉴) |

### 2-2. Fanatics Live — `https://www.fanatics.live/`
> 캡처: `images/fanaticslive_home_desktop.png`, `images/og_fanaticslive.jpg`

| 항목 | 실측 |
|---|---|
| 구조 | 히어로 카피 없이 **곧바로 방송 그리드** (다크 UI) |
| 카드 정보 | 좌상단 빨간 시청자 수 배지(40·13·30·23…), "Featured" 태그, 셀러 썸네일에 대문자 후킹 카피("SHOP NOW", "$1 START", "INSTANT RIPS!! DIAMOND GRAIL CHASING ALL NIGHT!!!") |
| 좌측 레일 | Recommended 셀러 + 팔로워 수(4.2K·14.5K·23.8K·12.1K), Categories: For You / Originals / NFL / NCAA FB / NBA / MLB |
| 신뢰 장치 | 별도 정품 섹션 없이 **시청자 수·팔로워 수**로 판단하게 함 |

### 2-3. LurkerTV — `https://lurker.tv/` (웹 + 확장프로그램 모델)
> 캡처: `images/lurkertv_home_desktop.png`

| 항목 | 실측 |
|---|---|
| eyebrow | "TWITCH. KICK. YOUR PEOPLE." |
| H1 | **"Stream together. Stay connected."** (둘째 줄만 보라색 강조) |
| 서브 | "Find creators through your Discord communities. Explore their streams, discover someone new and keep your community close." |
| CTA 2개 | "Explore communities ↗" / "Add your community" |
| 확장프로그램 카피 | "LESS SWITCHING. MORE DISCOVERING." → "Your community, in your browser." / "Install the LurkerTV extension, sign in with Discord and select an available server." + Get it for Chrome / Firefox |
| 3단계 | 01 Find your people → 02 Discover their creators → 03 Make it part of your day |
| 수익 | Featured communities(Patreon) + Featured supporters(Twitch 구독·Patreon) 노출 |

**배울 점**: 크롬 확장프로그램을 "부가 기능"이 아니라 **주 제품**으로 다룸. 3단계 안내 + 설치 스토어 버튼 2개가 첫 화면 안에 있음. 랭퀸누님 확장 배너가 그대로 참고할 구조.

### 2-4. LiveCue — `https://livecue.net/about`
> 캡처: `images/livecue_home_desktop.png`, `images/livecue_about_desktop.png`

| 항목 | 실측 |
|---|---|
| 포지션 | "who is streaming right now"만 답하는 **가벼운 디렉토리** |
| UI 원칙 | 카드형, **영상 플레이어·채팅 미탑재**, 외부 공식 페이지로 바로 이동(가볍게 유지) |
| 데이터 | 사용자 협업 등록 + 삭제 투표(`/deletions`) |
| 신뢰 고지 | "공식 API만 사용, 지정 쿼터 내", "공개 정보만 표시, 무단 스크래핑 없음" |
| 수익 | 유료 기능 없음(오픈 디렉토리) |

**배울 점**: 초기 버전은 LiveCue처럼 **플레이어 없이 카드 + 이동**만으로 시작하는 게 가볍고 빠름. 랭퀸누님 포털 1차 오픈에도 같은 방식 추천.

---

## 3. 9곳을 관통하는 공통 패턴

| # | 패턴 | 실제 사례 |
|---|---|---|
| 1 | 상단 검정 띠에 **LIVE 상태** 고정 | ZZOPACK "지금 방송 중이에요", TCG-LIVE "매일 19:00~익일 09:00" |
| 2 | **숫자 3~4칸**으로 신뢰 먼저 | ZZOPACK(재구매 70%·완판 16판·6,517장), 올댓(475·6.7만명), 포카맵(8,674곳) |
| 3 | **잔여 수량·마감 카운트**로 희소성 | ZZOPACK "남은 4개", WYYYES "마감 D-14" |
| 4 | **LAST ONE / 1장** 배지 | ZZOPACK 오리파 금장 라인업 |
| 5 | 무료·0원을 첫 줄에 | 올댓 "입점비·월 이용료 0원", 포카맵 "무료" |
| 6 | **셀러 모집 동선을 1등 메뉴에** | Whatnot "Become a Seller", 올댓 "나도 이 상품 팔기" |
| 7 | 3단계 HOW TO | ZZOPACK, LurkerTV, LiveCue |
| 8 | 별도 신뢰 섹션(정품·입금확인·보관함) | ZZOPACK TRUST, TCG-LIVE "정품·순서대로 개봉" |
| 9 | 앱 다운로드(QR/배지) 반복 | Whatnot(전 섹션 QR), WYYYES, 포카맵 팝업 |
| 10 | 19세·환불 고지를 푸터에 명시 | ZZOPACK (만 19세, 단순 변심 환불 불가) |

---

## 4. 유튜브 광고·프로모션 실측

### 4-1. 실제 게재 중인 유료 광고 (검증됨)

**Whatnot Inc. — 동영상 광고 (Google 광고 투명성 센터)**
- 확인 경로: `adstransparency.google.com` → 웹사이트 `whatnot.com` 검색
- 확인 내용: 해당 도메인 광고 **약 600개**. 광고주 계정은 `Whatnot Inc.`(인증)와 `Pera Greem LLC`(인증)로 나뉨
- 동영상 광고 1건 상세: **형식 동영상 / 마지막 게재일 2026년 12월 17일(당일) / 대안 2개**
- 크리에이티브 표기: 재생 화면 좌상단 **"Shop Live on Whatnot / by whatnot.com"**, 우측 상단 파란 **"Download"** 버튼, 길이 **0:15**, 스킵 카운트다운 5초
- 첫 프레임 연출: 욕실 세트에서 남성이 노란 물건을 들고 나오는 **코미디 스케치**. 제품 나열이 아니라 "상황극"으로 시선을 잡고, 앱 설치로만 연결
- 디스플레이 광고 카피(같은 계정): **"Your pulls have an audience"** / "Apply in minutes, go live from your phone, and get paid fast after every sale." / 버튼 "Open"
- 캡처: `images/ytad_whatnot_adstransparency_list.png`(목록·광고 문구), `images/ytad_whatnot_instream_frame.png`(재생 프레임)

**읽는 법**: Whatnot은 ①시청자용(코미디 영상 → 앱 설치) ②판매자용("Your pulls have an audience" → 셀러 신청) 두 갈래로 광고를 나눠 돌린다. 판매자용 카피의 핵심은 **"네 뽑기 방송에도 관객이 있다 + 폰만 있으면 오늘 바로 + 판매 후 정산 빠름"** 3박자.

### 4-2. 브랜드 공식 캠페인 영상 (유료 집행과 같은 캠페인명)

| 플랫폼 | 영상 | 링크 | 조회·시점 |
|---|---|---|---|
| Whatnot | "Blown Away \| Take a Shopping Trip, Live on Whatnot" | `https://www.youtube.com/watch?v=kvXlsPTMqns` | 14,425,244회 · 1개월 전 |
| Whatnot | "Cam Skattebo's Trip \| Take a Shopping Trip, Live on Whatnot" | `https://www.youtube.com/watch?v=jZ3qHonTMy8` | 3,119,747회 · 1개월 전 |
| Whatnot | "Me Time \| Take a Shopping Trip, Live on Whatnot" | `https://www.youtube.com/watch?v=4GDA3VpMuQ0` | 48,776회 · 1개월 전 |
| Whatnot | "Welcome to Whatnot \| The #1 Live Shopping Marketplace" | `https://www.youtube.com/watch?v=cZJKwgbZ6rI` | 1,739회 · 2개월 전 |
| Fanatics Live | "The Future of Breaking: Instant Rips Is Here" | `https://www.youtube.com/watch?v=omQAq0aqmKQ` | 3,194회 · 1년 전 |
| 와이스 WYYYES | "포켓몬 카드 컬렉터라면? 당연히 와이스!" | `https://www.youtube.com/watch?v=aAj6Z_X1BKY` | 219,134회 · 8개월 전 |
| 와이스 WYYYES | "카드 컬렉터라면? 당연히 와이스지!" | `https://www.youtube.com/watch?v=-oMuKezvl-s` | 275,063회 · 10개월 전 |

> 주의: 위 영상들은 **브랜드 공식 채널 업로드 영상**이다. 개별 영상이 유료 광고로 송출됐다는 표기는 광고 투명성 센터에서 크리에이티브 단위로 확인해야 한다(4-3 참고). 다만 Whatnot의 "Take a Shopping Trip" 3편이 1개월 전 업로드로 **조회 1,400만/310만**을 기록한 것은 유료 미디어 집행과 함께 일어나는 전형적 패턴이고, 같은 계정이 같은 시점에 유료 동영상 광고(600건)를 돌리고 있는 것이 확인됐다.

**썸네일 분석(실제 이미지 확인)**
- Whatnot `kvXlsPTMqns`: 레트로 살롱 세트, 인물이 폰을 든 코미디 연출, 화면 왼쪽 1/3에 대형 노란 타이포 "TAKE A SHOPPING TRIP", 하단에 브랜드 로고. **제품 컷 없음 → 브랜드 인지 목적**
- Fanatics `omQAq0aqmKQ`: 인물 없이 무지개 크롬 타이포 "INSTANT RIPS" + 중앙에 팩 실물 1개. **제품·기능 직관형**
- 와이스 `aAj6Z_X1BKY`: 좌측 남색 패널에 "포켓몬 카드 컬렉터라면? / 당연히 와이스" + 앱스토어 배지, 우측에 실제 라이브 판매 화면(가격·구매 버튼 노출). **질문형 헤드라인 + 실사용 화면**
- MANPYBREAK 라이브 `sTGkct5Uo9o`: "PSA10 200구 오리파 / HIT LINEUP / 일반 당첨 10장 / LAST ONE 금텍박스 피카츄 V PSA10" — **당첨 라인업 그리드 + LAST ONE**. 국내 대리깡 방송 썸네일 표준

### 4-3. 추가 확인이 필요한 것 (정직하게)

- 와이스·쪼팩·TCG-LIVE·Fanatics의 **유료 유튜브 광고 게재 여부**는 확인하지 못했다. 광고 투명성 센터에서 `wyyyes.com`, `zzopack.com`, `tcglive.kr`, `fanatics.live`를 조회하려 했으나, 조회 도중 원격 브라우저 세션 크레딧이 소진되어 결과 화면을 받지 못함(결과를 못 본 것을 "광고 없음"으로 쓰지 않는다).
- 국내 대리깡 관련 영상의 첫 3초 멘트는 **영상 재생으로 확인하지 못함**. 아래 후킹 카피는 제목·썸네일·오버레이에서 실제로 읽은 문장만 인용했다.

### 4-4. 국내 라이브 방송 제목에서 확인한 후킹 패턴 (실제 노출 문구)

| 유형 | 실제 문구 |
|---|---|
| 희귀·고가 자극 | "포켓몬카드 경매로 3시간 만에 650만원 벌기🔥 한 장에 271만원에 팔린 싱글카드의 정체는⁉️" (헨리뷰, 와이스 협업) |
| 라인업 제시 | "PSA10 200구 오리파 / HIT LINEUP / 일반 당첨 10장 / LAST ONE 금텍박스 피카츄 V PSA10" |
| 최저가 경쟁 | "포켓몬 원피스 최저가 맛집!!🔥 대리깡, 카드깡, 라이브 브레이크" (WEHIT 위히트 TCG) |
| 이모지 + 대괄호 태그 | "🔴 [LIVE] 신규 포켓몬 PSA10 오리파 오픈🔥 리자몽 & 피카츄를 잡아라!" |

---

## 5. 랭퀸누님 배너·광고 카피 레퍼런스 5종

> 대상: ①대리깡 통합 포털 ②유튜브 브랜드 채널 「랭퀸누님」 ③크롬 확장프로그램 ④본인 채널의 판매 사이트로 보내는 링크 배너
> 근거: 위 1~4의 실측 카피 구조를 랭퀸누님 자산에 맞게 재조립. 수치는 실제 확인 전이므로 **비워 두거나 "확인 후 기입"** 표시했다(없는 숫자를 만들지 않는다).

### ① 포털 메인 히어로
- 헤드라인: **"지금 켜져 있는 대리깡, 한 화면에"**
- 서브: "국내 라이브 방송만 모아 실시간 정리 · 랭퀸누님이 직접 본 방송만 올립니다"
- CTA 2개: `지금 방송 보기` / `내 채널 올리기`
- 하단 4칸: `방송 {n}개` · `시청자 {n}명` · `오늘 뽑기 {n}건` · `등록 채널 {n}개` *(값은 실측 후 기입)*
- 근거: 올댓 "라이브 475 · 6.7만명", 포카맵 "8,674곳", ZZOPACK 숫자 4칸

### ② 확장프로그램 설치 배너 (포털 상단 고정)
- 헤드라인: **"유튜브 켜면, 대리깡 방송이 먼저 보입니다"**
- 서브: "설치 3초 · 새 탭만 열면 오늘 뽑기 라인업이 자동으로 갱신"
- CTA: `Chrome에 추가 (무료)` + 보조 링크 `설치 방법 보기`
- 근거: LurkerTV "Your community, in your browser." + 설치 스토어 버튼 / Whatnot 전 섹션 QR 반복

### ③ 유튜브 채널 → 포털 유입 배너 (영상 고정 댓글·설명란·채널 배너)
- 헤드라인: **"랭퀸누님이 고른 방송만 모았습니다"**
- 서브: "뽑기 결과는 방송에서 바로 · 카드 뽑는 순서까지 그대로"
- CTA: `전체 방송 보기 →`
- 근거: 와이스 "포켓몬 카드 컬렉터라면? 당연히 와이스" 식의 **질문·단정형 한 줄** + 실사용 화면 노출

### ④ 셀러(방송자) 모집 배너
- 헤드라인: **"네 방송에도 관객이 필요하다면"**
- 서브: "포털에 채널 등록 무료 · 방송 켜면 목록 맨 위로 · 랭퀸누님 채널에서 소개"
- CTA: `내 채널 등록하기`
- 근거: 올댓 "계정은 날아가도, 손님은 남게 / 입점비·월 이용료 0원", Whatnot "Your pulls have an audience / go live from your phone / get paid fast"

### ⑤ 신뢰·안전 배너 (푸터 위)
- 헤드라인: **"정품 박스만, 순서대로"**
- 3줄: "① 입금 확인 뒤 열립니다 ② 결과는 방송에서 그대로 공개 ③ 문제 생기면 랭퀸누님 채널로 문의"
- 각주(필수): "19세 이상 이용 · 결과 확정 후 단순 변심 환불 불가" *(자사 정책 확정 후 문구 확정)*
- 근거: ZZOPACK TRUST 3줄 + 19세·환불 고지, TCG-LIVE "정품 · 결제 후 방송에서 순서대로 개봉"

---

## 6. 랭퀸누님 유튜브 광고 대본·후킹 카피 3종

> 원칙: ①첫 3초에 "상황 + 한 문장" ②중반은 실제 방송 화면 ③마지막 3초에 한 가지 행동만 요청.
> **정책 체크(반드시 확인)**: 뽑기·경매 소재는 유튜브 광고 정책상 도박·복권류로 해석될 수 있어 게재가 거절될 수 있다. 유료 집행 전 ①19세 이상 타겟팅 ②"당첨 확률·환불 불가" 고지 자막 ③"수익 보장" 표현 금지 — 3가지를 넣고, 거절되면 오가닉 쇼츠로 돌리는 것을 전제로 만든다.

### 대본 A — 인피드(스킵 가능) 30초 · 시청자 모으기
| 구간 | 화면 | 내레이션·자막 |
|---|---|---|
| 0~3s | 카드가 쏟아지는 손 클로즈업 → 흔들리는 캠 | 자막: **"이 카드, 방금 뽑혔습니다"** (내레이션 없이 효과음만) |
| 3~8s | 실제 방송 화면 3개를 0.5초씩 빠르게 컷 | 자막: "국내 대리깡 방송, 지금 {n}개 켜져 있음" |
| 8~15s | 랭퀸누님 캐릭터가 화면을 가리키며 목록을 훑는 연출 | 내레이션: "지금 켜진 방송만 모아서, 랭퀸누님이 직접 보고 올립니다" |
| 15~25s | 확장프로그램 설치 장면(새 탭 → 목록 자동 갱신) | 자막: "새 탭 열면 오늘 라인업 자동 갱신 · 설치 3초" |
| 25~30s | 엔드카드: 포털 로고 + 채널 로고 | 자막: **"지금 방송 보러 가기 👉 고정 댓글"** |

### 대본 B — 쇼츠(세로 9:16) 15초 · 확장프로그램 설치
| 구간 | 화면 | 카피 |
|---|---|---|
| 0~2s | 세로 화면 꽉 채운 카드 1장이 화면으로 날아옴 | 자막: **"유튜브만 켜면 대리깡이 왜 안 보이지?"** |
| 2~6s | 유튜브 피드 → 대리깡 방송이 사라지는 연출(빈 화면) | 자막: "알고리즘이 안 보여주니까" |
| 6~11s | 크롬에 확장 설치 → 새 탭에 방송 목록 | 자막: "설치 3초, 새 탭에 오늘 방송 전부" |
| 11~15s | 손가락으로 방송 1개 탭 | 자막: **"고정 댓글에 설치 링크"** |

### 대본 C — 오가닉 쇼츠 20초 · 채널 브랜딩(랭퀸누님 캐릭터 노출)
| 구간 | 화면 | 카피 |
|---|---|---|
| 0~3s | 랭퀸누님 캐릭터가 카드 뭉치를 탁 내려놓고 카메라 응시 | 자막: **"오늘 이 중에 뭐가 나올까요"** |
| 3~10s | 실제 개봉 장면으로 컷 전환(카드 넘기는 소리 강조) | 자막: "결과는 방송에서" (얼굴·개인정보 노출 금지) |
| 10~16s | 방송 제목·라인업 표를 화면에 띄움 | 자막: "라인업·잔여 수량은 포털에서 실시간" |
| 16~20s | 채널 프로필 + 구독 버튼 | 자막: **"매일 저녁, 랭퀸누님과 같이 뽑기"** |

### 후킹 카피 풀 (첫 3초용, 골라 쓰기)
1. "이 카드, 방금 뽑혔습니다"
2. "유튜브만 켜면 대리깡이 왜 안 보이지?"
3. "오늘 이 중에 뭐가 나올까요"
4. "방송 {n}개 켜져 있는데, 다 보고 계세요?"
5. "라인업부터 확인하고 들어가세요"
6. "카드 뽑는 순서, 그대로 보여드립니다"

---

## 7. 저장된 이미지 목록

### 사이트 캡처 (`images/`)
| 파일 | 내용 |
|---|---|
| `wyyyes_landing_desktop.png` | 와이스 웹 랜딩(앱 다운로드 유도 + 피드) |
| `wyyyes_yearend_event_desktop.png` | 와이스 연말 LEVEL UP 챌린지 이벤트(Lv1~5 표) |
| `og_wyyyes_kr.jpg` | 와이스 og:image 1600×800 |
| `allthatlive_home_desktop.png` | 올댓라이브 홈 전체 |
| `allthatlive_hero_banner2.png` | "올댓 "찐" 라이브" 히어로 배너(2/9) |
| `og_allthatlive.jpg` | 올댓라이브 og 1200×630 |
| `zzopack_home_desktop.png` | 쪼팩 홈(숫자 4칸·잔여 수량·LAST ONE) |
| `og_zzopack.png` | 쪼팩 og 1200×630 |
| `zzopack_gacha_gogh_pikachu.jpg` | 오리파 「고흐 피카츄를 잡아라!」 썸네일 |
| `zzopack_gacha_pika_museum.jpg` | 오리파 「피카츄 미술관」 썸네일 |
| `zzopack_gacha_boss5k.jpg` | 오리파 「보스 피카츄 5천원」 썸네일 |
| `zzopack_gacha_manga10k.jpg` | 오리파 「망가 10장」 썸네일 |
| `zzopack_gacha_umbreon20k.jpg` | 오리파 「달빛 에브이」 썸네일 |
| `tcglive_home_desktop.png` | TCG-LIVE 히어로("매일 라이브로 뜯는 카톤브레이크") |
| `og_tcglive.webp` | TCG-LIVE og |
| `pokamap_map_desktop.png` | 포카맵 지도·사이드바 |
| `pokamap_app_launch_popup.png` | 포카맵 앱 출시 팝업 |
| `og_pokamap.jpg` | 포카맵 og 1200×1200 |
| `whatnot_home_desktop.png` | Whatnot 히어로 |
| `fanaticslive_home_desktop.png` | Fanatics Live 방송 그리드 |
| `og_fanaticslive.jpg` | Fanatics Live og 2400×1260 |
| `lurkertv_home_desktop.png` | LurkerTV 히어로 + 확장·서포터 레일 |
| `livecue_home_desktop.png` | LiveCue 카드 디렉토리 |
| `livecue_about_desktop.png` | LiveCue 소개(가벼운 UI·공식 API 원칙) |

### 유튜브 광고·프로모션 (`images/`, `images/yt/`)
| 파일 | 내용 |
|---|---|
| `ytad_whatnot_adstransparency_list.png` | 광고 투명성 센터 whatnot.com 결과(광고 약 600개, "Your pulls have an audience") |
| `ytad_whatnot_instream_frame.png` | Whatnot 15초 동영상 광고 재생 프레임 |
| `yt/yt_kvXlsPTMqns_whatnot_campaign.jpg` | Whatnot "Take a Shopping Trip" 캠페인 썸네일 |
| `yt/yt_jZ3qHonTMy8_whatnot_campaign2.jpg` | Whatnot 캠페인 2 |
| `yt/yt_4GDA3VpMuQ0_whatnot_campaign3.jpg` | Whatnot 캠페인 3 |
| `yt/yt_cZJKwgbZ6rI_whatnot_brand.jpg` | "Welcome to Whatnot" 브랜드 영상 |
| `yt/yt_omQAq0aqmKQ_fanatics_instantrips.jpg` | Fanatics "INSTANT RIPS" |
| `yt/yt_aAj6Z_X1BKY_wyyyes_brand.jpg` | 와이스 "포켓몬 카드 컬렉터라면? 당연히 와이스!" |
| `yt/yt_4CeKj8KT24A_wyyyes_collab.jpg` | 와이스 박스 개봉 협업 영상(메타몽천재) |
| `yt/yt_yVfm0xzoZNE_henryview_ppl.jpg` | 헨리뷰 × 와이스 PPL 영상 |
| `yt/yt_sTGkct5Uo9o_manpybreak_live.jpg` | MANPYBREAK 대리깡 방송 썸네일(라인업·LAST ONE) |
| `yt/yt_4CTLXmCUw14_wehittc_live.jpg` | WEHIT 위히트 TCG 방송 썸네일 |

---

## 8. 남은 일

1. **모바일 뷰포트 캡처** — 9곳 모두 데스크톱만 있음. 브라우저 세션 복구 후 390px 기준 1회 재캡처 권장.
2. **유료 광고 추가 확인** — `adstransparency.google.com`에서 `wyyyes.com`, `zzopack.com`, `tcglive.kr`, `fanatics.live` 조회(현재는 whatnot.com만 확인).
3. **국내 영상 첫 3초 멘트** — 실제 재생으로 확인하지 못함. 필요하면 지정 영상 3~4개를 재생해 대사 단위로 받아 적어야 함.
