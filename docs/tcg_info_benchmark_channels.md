# 🔍 카드·굿즈 정보·시세 벤치마킹 채널 실측 수집

- **측정 시각**: 2026-12-20 (Asia/Seoul) · YouTube Data API v3 실측 + 썸네일 판독
- **수집 규모**: 최종 검증 **67채널** — 🇰🇷 국내 24 · 🇺🇸 영어권 27 · 🇯🇵 일본 16
- **후보 풀**: 검색 질의 109개(국내 61·해외 영어 32·일본 16) → 후보 채널 **2,092곳** 메타·최근 업로드 40편씩 표본 조사(영상 통계 68,259건) → 정보형/뉴스형/해설형만 선별
- **선별 기준**: ① 대리깡·라이브·언박싱 개봉이 주력이 아닐 것 ② 시세·비화·발매·입고·가품·행사 등 **정보성 제목 비중이 높을 것** ③ 최근 30일(2026-11-20~12-20) 업로드나 대표 고조회수 영상이 있을 것
- **기준 모델**: `카드진`(UCo3NLjNjKene-TR2fTupz3A) — 2026-11-25 개설, 구독 553, 77편, 누적 67.2만 회

> ⚠️ **확인한 것과 확인 안 한 것**
> - 조회수·구독자·영상 수·개설일·영상 길이는 API 응답 실측값이다.
> - **포맷(무얼굴/얼굴 출연)** 은 채널별 최고 조회수 썸네일 1장씩(67장, `work/tcg_info_bench/sheets/sheet_1~6.jpg`)과 제목·길이·채널 설명으로 판독했다. **본편 영상 재생 시청·음성/자막 실제 검수는 하지 않았다.** '얼굴 출연'은 썸네일에 얼굴이 나온 경우, '무얼굴'은 썸네일·설명상 진행자 얼굴이 없는 경우다.
> - '최근 30일' 통계는 채널별 최신 업로드 40편 표본 기준이라, 업로드가 많은 채널은 30일 전체가 아닐 수 있다.
> - 구독자·조회수는 측정 시점 값이며 이후 변한다.

## 1. 한눈에 — 핵심 요약

| 구분 | 채널 | 규모(구독·누적) | 한 줄 이유 |
|---|---|---|---|
| 🇰🇷 국내 1 | **카드진** | 553 · 67.2만 | 기준 모델. 30초대 비화 쇼츠 + 5분 시세 롱폼을 매일 3~4편 |
| 🇰🇷 국내 2 | **폴카드** | 87 · 11.8만 | 개설 1개월 신생. 쇼츠(정오·18시) + 롱폼(18시) 일 3편 시세·발매·행사 포맷을 그대로 공개 |
| 🇰🇷 국내 3 | **팩토코리아** | 1.1만 · 7.5만 | '카드 한 장의 이야기' 5분 해설. `1,939만 원 릴리에` 등 비화·시세 |
| 🇰🇷 국내 4 | **골든아카이브** | 2,500 · 704만 | 56편으로 누적 704만 회. '희귀한 이유' 50초 비화가 주력 |
| 🇰🇷 국내 5 | **유감독** | 7.33만 · 2,268만 | 오리파 조작 의혹·BRG 가품 논란·서카페 취재 롱폼 다큐 |
| 🌍 해외 1 | **Hustler's Math** | 1.27만 · 310만 | 스캘퍼·리셀러 붕괴를 카툰+차트 30분 에세이로 (16.2만·11.9만 회) |
| 🌍 해외 2 | **Collector's Corner TCG** | 4.06만 · 862만 | '30주년이 TCG를 망친 방법' 14.9만 회. 무얼굴 시장 분석 13분 |
| 🌍 해외 3 | **PokePulse** | 1.22만 · 213만 | '$66만 가짜 카드?'·'3.5억 불 가품 판매범' 사건·논란 스토리텔링 |
| 🌍 해외 4 | **Danny Phantump** | 25.1만 · 3,537만 | '30주년 영원히 절판 루머' 12.4만 회. 뉴스·루머 22분 해설 |
| 🌍 해외 5 | **Pawn Goldmine** | 13.5만 · 3.49억 | 전당포 감정 비화 40초 쇼츠. '역대 최고가 Funko Pop' 616만 회 |
| 🇯🇵 일본 1 | **ポケカ最新情報研究所しょう** | 1.63만 · 2,239만 | '12/14 포케카 30th 최신정보' 78.6만 회. 매일 1~2분 뉴스 쇼츠 |
| 🇯🇵 일본 2 | **タイヘイ@サウスTV** | 1.55만 · 7,623만 | 유희왕 1분 해설 쇼츠 1일 1편. 36.5만·28.3만 회 |
| 🇯🇵 일본 3 | **トレチャン** | 3,530 · 35.9만 | 재판매·추첨·시세 속보만 매일. 로손/세븐 입고 정보 |

### 대표 추천 — 랭퀸누님 브랜드 채널에 바로 가져올 것

**국내 TOP 5**
1. **카드진** — ①비화 쇼츠(40초)+롱폼(5분) ②썸네일은 카드 실물+숫자 한 개(예: `22억 원`) ③매일 3~4편. 랭퀸누님 도감 급등 수치를 그대로 숫자 후킹으로 바꿀 수 있음.
2. **폴카드** — 카드진보다 한 단계 체계적: 쇼츠 정오 12시·저녁 6시, 롱폼 저녁 6시. `12월 카드쇼 어디 가지?`(4,496회)처럼 **오프라인 행사 정리**가 이미 터지는 소재. 랭퀸누님 행사 달력과 정확히 겹침.
3. **팩토코리아** — `한 장에 1,939만 원, 릴리에 카드는 왜 비쌀까?`(3,473회), `5년 전 25주년 박스, 지금은 10배?`(2,808회). '왜 비쌀까' 해설 + 19초 쇼츠 파생. 도감 시세 화면을 영상으로 옮기기 좋음.
4. **골든아카이브** — 56편·누적 704만 회의 효율. `최강의 신 3마리가 희귀한 이유`(98,638회), `포켓몬 카드 뒷면이 진짜여도 속는 이유`(93,321회), `다크라이&블래키 30% 떡락한 이유`(32,787회). **'이유' 한 단어가 후킹**.
5. **유감독** — 20~30분 취재 다큐(`오리파 의혹` 7.5만, `BRG 가품 논란` 6.0만, `서울 카드 페스타` 5.2만). 랭퀸누님이 주기 어려운 신뢰도·차별화 포인트.

**해외 TOP 5**
1. **Hustler's Math** — 금액 추이($1,600→$35) 카툰 한 컷 + 30분 에세이. 무얼굴·자료 중심의 장편 모델.
2. **Collector's Corner TCG** — `How Pokémon's 30th Anniversary KILLED the TCG`(14.9만), `Pokémon Cards Are About to Change Forever`(10.5만). 카드+빨간 타이포 썸네일 공식.
3. **PokePulse** — `Did Someone Just Fake a $660,000 Pokémon Card?`(9.7만), `$350M in Fakes` 사건물. 가품·법정 공방은 조회수가 크게 붙음.
4. **Danny Phantump** — 25.1만 구독. 절판·재판매 루머를 뉴스처럼 다룸(`NEVER Reprinting` 12.4만).
5. **Pawn Goldmine** — 굿즈·피규어·레고 감정 비화 40초 쇼츠(616만·131만·117만 회). 랭퀸누님 굿즈 소재에 이식할 포맷.

**일본 TOP 3**
1. **ポケカ最新情報研究所しょう** — `12月14日のポケカ30thの最新情報がとんでもないことに...` **786,080회**. 날짜+최신정보 제목 공식.
2. **タイヘイ@サウスTV**【유희왕 해설】 — 1분 쇼츠를 매일. `オシリスの天空竜` 36.5만 회.
3. **トレチャン** — 재판매·추첨·시세 속보만. 편의점 입고(로손·세븐)를 44초 쇼츠로.

## 2. 잘 터지는 영상 소재 패턴 TOP 7

최종 67채널의 최근 30일 영상 **1,519편** 제목을 키워드로 분류하고, 각 채널의 최근 30일 중앙 조회수 대비 배수로 측정했다(배수는 50배에서 컷, Pawn Goldmine 같은 초대형 채널이 평균을 끌어올리므로 **중앙값과 평균을 함께** 적음).

| # | 패턴 | 최근 1,519편 중 비중 | 조회 배수(중앙/평균) | 왜 먹히나 | 대표 실측 |
|---|---|---|---|---|---|
| 1 | **금액·숫자로 첫 문장 후킹** | 16.5% (251편) | 1.00x / **1.63x** | 제목 첫 글자에 원·엔·달러·배수·%를 박는다 | 카드진 `22억 원`, 팩토 `1,939만 원`, Hustler's `$1,600→$35`, JP `5,200円⇒85,000円` |
| 2 | **'왜/이유/비화' 서사** | 6.8% (104편) | 1.01x / **2.13x** | 가격이 아니라 사연·역사를 설명 | 골든아카이브 `희귀한 이유` 98,638 · Collector's Corner `How 30th KILLED the TCG` 149,250 |
| 3 | **가품·정품·사기·논란 고발** | 3.3% (50편) | **1.14x** / **2.72x** | 공포·분노가 가장 강한 반응. 빈도는 낮지만 배수가 최고 | 유감독 `오리파 조작 의혹` 75,022 · PokePulse `$660,000 가짜 카드?` 97,236 · MTR LABS PSA 가품 13,618 |
| 4 | **폭락·급등·위기·공황** | 16.5% (250편) | **1.10x** / 1.59x | 손실 회피·기회 포착 심리 | Kyra `Investment Bubble Is Finally Bursting` 194,571 · 카드진 `내년엔 본격 폭락장?` 7,103 · ポケラボ `大暴落` 41,230 |
| 5 | **랭킹·TOP N · 10초 데이터 시리즈** | 17.7% (269편) | 1.00x / 1.35x | 비교·순위 욕구 + 자동화 가능 | PULLPUNK `Top 50 Most Expensive Lugia` 17,094 · ポケカ相場ランキング 23,394 · 10秒ランキング(구독 38) 47,603 |
| 6 | **발매·입고·재판매·추첨·행사 속보** | 17.2% (262편) | 1.01x / 1.39x | '오늘/지금' 시의성 | しょう `12/14 30th 最新情報` **786,080** · トレチャン 13,219 · 포켓깨비 `롯데마트 입고` 1,477 · 폴카드 `12월 카드쇼 5곳` 4,496 |
| 7 | **가격 맞히기·비교·등급(퀴즈)** | 9.6% (146편) | 0.88x / 1.46x | 댓글 참여 유도, 제작 난이도 낮음 | 파란얼룩 `라프라스 가격퀴즈` 174,283 · 가챠팍 `60배 차이` 157,867 · Skypiea `OP-18 top cards, 1주일 뒤` 21,917 |

**패턴별 랭퀸누님 적용 포인트**
- ①금액 후킹: 랭퀸누님 `도감·시세`의 급등 카드·굿즈 가격을 제목 첫머리에. 예 `3만 8천 원짜리가 464만 원?` → `내 도감에 든 ○○카드, 지금 얼마?`
- ②비화: 도감 시세에 붙은 카드·굿즈 사연을 30~45초 쇼츠로. ③고발: 대리깡 채널 데이터(1,693곳)로 '오리파 사고 채널' 통계·주의 환기.
- ④폭락: 랭퀸누님 도감 급등/급락 차트를 그대로 캡처. ⑤랭킹: '이번 주 랭퀸누님 도감 TOP 10' 주간 자동 시리즈.
- ⑥속보: 서울카드쇼·이치방쿠지·라부부 입고/추첨 달력. ⑦퀴즈: 랭퀸깡 포인트 이벤트와 연동(정답 댓글 → 포인트).

## 3-1. 전체 채널 표 — 🇰🇷 국내 채널 (24곳)

| # | 채널 | 개설일 | 구독 | 영상 | 누적 조회 | 포맷 | 최근 30일 대표 영상(조회) | 가져올 소재 |
|---|---|---|---|---|---|---|---|---|
| KR1 | [카드진](https://www.youtube.com/channel/UCo3NLjNjKene-TR2fTupz3A) | 2026-11-25 | 553 | 77 | 672,288 | 무얼굴 | 이름 옆 별 하나가 22억 원을 만든 포켓몬카드 (38,686) | 기준 모델. 비싼 카드 비화+발매 소식 40초 쇼츠, 5분 롱폼 |
| KR2 | [폴카드](https://www.youtube.com/channel/UCRfp79clZ-ugRxaYhcb77Yg) | 2026-11-21 | 87 | 119 | 117,933 | 무얼굴 | 포켓몬 영화 특전 카드, 역대 시세 TOP 10 \| 300만… (10,548) | 시세·경매·발매 일정 쇼츠+롱폼 데일리 포맷 |
| KR3 | [팩토코리아](https://www.youtube.com/channel/UCSqwefmhmtzCfEMMV_OrmVg) | 2024-09-12 | 11,100 | 72 | 74,869 | 무얼굴 | 한 장에 1,939만 원, 릴리에 카드는 왜 비쌀까? (3,473) | 일본판 실거래가 기반 신작 시세·카드 이야기 5분 해설 |
| KR4 | [골든아카이브](https://www.youtube.com/channel/UC6R0RUsUUPS5vTP9cpSDaPw) | 2026-08-18 | 2,500 | 56 | 7,041,156 | 무얼굴 | 최강의 신 3마리가 희귀한 이유 (98,638) | 희귀한 이유·가품 주의 50초 비화형 |
| KR5 | [파란얼룩](https://www.youtube.com/channel/UCixuZXgS_CXZntE3FqAn8tA) | 2024-11-04 | 7,940 | 129 | 13,798,982 | 무얼굴 | 포켓몬카드 라프라스 가격퀴즈! (174,283) | 포켓몬카드 가격 맞히기 퀴즈 쇼츠 |
| KR6 | [MTR LABS](https://www.youtube.com/channel/UCPuNGXqPrIL6HD14u9j0bxA) | 2026-05-27 | 514 | 63 | 323,983 | 무얼굴(손·장비) | PSA 가품, 이제 홀로그램까지 복제합니다! 포켓몬카드 정품 … (13,618) | 정품·가품 구별, PSA 가품, 카드 부업 실측 |
| KR7 | [탑로더](https://www.youtube.com/channel/UChCirUJnGlB-S9MAnKC-22Q) | 2017-06-02 | 3,070 | 23 | 239,029 | 무얼굴(손) | 최근 30일 없음 · 일본판 포켓몬 박스, 비닐 있어도 믿으면 안 되는 이유 (2026-06-07 · 67,464) | 정가 구매 루트·박스 분석·시세 읽는 법 |
| KR8 | [카드 시세 연구소 \| 원피스·포켓몬](https://www.youtube.com/channel/UCcyAHqzj_NRPV37SheZ4JoA) | 2008-05-15 | 211 | 88 | 46,143 | 무얼굴 | 827%는 8일 갔다 \| 12월 2주차 카드 시세 결산 (원… (1,256) | 주간 시세 결산 롱폼+일일 급등 쇼츠 |
| KR9 | [카드백과](https://www.youtube.com/channel/UCMdbtIFUdzGLeVhK4C8yJzA) | 2023-12-10 | 99 | 20 | 56,808 | 무얼굴 | 포켓몬 카드, 지금이 저점일까? (18,177) | 지금이 저점일까·한글판 반값 투자 분석 |
| KR10 | [오늘도카드깡](https://www.youtube.com/channel/UCbSYBWKdHGGf-IvnskFG6fg) | 2026-06-29 | 388 | 49 | 222,712 | 무얼굴 | 망해가는 포켓몬카드 박스팔이의 회생 방안 (4,010) | 카드 판매·수입·박스팔이 수익 구조 실화 |
| KR11 | [TCG샵 사람들](https://www.youtube.com/channel/UCbSbvCngymnA1II0VZBrwkQ) | 2016-07-24 | 1,310 | 120 | 369,676 | 얼굴 출연 | 카드샵은 호황인데, 내년엔 버티기 어려운 사람이 많을 것 같습… (7,188) | TCG샵 사장의 업계·창업 인사이트 |
| KR12 | [포켓깨비](https://www.youtube.com/channel/UCloccbjO6NWgNQDA2s_RPDw) | 2020-04-24 | 173 | 14 | 5,871 | 무얼굴 | 🚨 12월 5일 롯데마트 포켓몬 카드 입고 소식! 30주년 박… (1,477) | 롯데마트 입고·품절·재입고 소식 쇼츠 |
| KR13 | [PokéTick \| 포케틱](https://www.youtube.com/channel/UC_PAFwY0NV4yXPHrwccbeSw) | 2026-11-19 | 6 | 28 | 23,204 | 무얼굴 | 포켓몬 30년 아트북 발매, BOOK1·2·3 뭐가 다를까? (2,679) | 카드·박스 시세 차트 추적 |
| KR14 | [포카츄](https://www.youtube.com/channel/UC-XRoYFSc-dI5kJJtqUzBwA) | 2026-05-27 | 182 | 367 | 296,607 | 무얼굴 | 아르세우스 카드, 지금 얼마일까? 시대별 시세 (1,652) | 시대별 시세·가격 퀴즈 10~19초 쇼츠 |
| KR15 | [포켓카](https://www.youtube.com/channel/UC3WIlxfz8iUCgVv2hdUwWoA) | 2025-12-28 | 751 | 46 | 568,594 | 무얼굴 | 포켓몬 카드 30년 중 단 30장만 뽑힌 이유 (2,162) | 가짜 구별·카드 비화 쇼츠 |
| KR16 | [원팩tv](https://www.youtube.com/channel/UCmNebt-mYo1vLRBhhmTs1pw) | 2025-09-21 | 415 | 112 | 199,442 | 무얼굴 | 12월 18일 신팩 파동시커 선행발매! MUR·SAR 정리🔥 … (1,482) | 신팩 선행발매·구성 정리 속보 쇼츠 |
| KR17 | [금빛박물관](https://www.youtube.com/channel/UCs4f8RaoifppDDmuigMagQA) | 2012-11-06 | 554 | 50 | 88,300 | 무얼굴(손) | 2004년 한글판 포켓몬 팩, 22년 만에 개봉한 결과ㅋㅋ  … (7,776) | 희귀 카드 비화·PSA 감정 중단 뉴스 |
| KR18 | [유감독](https://www.youtube.com/channel/UCbs5PGhSSkpxg1Ak0MIAESw) | 2015-01-23 | 73,300 | 284 | 22,680,484 | 얼굴 출연 | [오리파 의혹 1편] 포켓몬 1등 카드 위치가 바뀌었다? 직접… (75,022) | 오리파 조작 의혹·가품 논란·서카페 취재 다큐 |
| KR19 | [CHOSIM](https://www.youtube.com/channel/UC75lZzaXiCn0EYTwg9MB5vg) | 2015-06-12 | 439,000 | 1,402 | 70,823,622 | 얼굴 출연 | "등급 결과 떴다!! 10점 잉어킹은 금색 왕관으로 꾸며 줬습… (8,577) | 그레이딩 결과·등급 트렌드 |
| KR20 | [애니캡슐](https://www.youtube.com/channel/UCaeFhVIyL1mZORL6ZeFUP3g) | 2025-06-27 | 10,400 | 186 | 45,377,736 | 무얼굴 | 중국을 노리고 만든 미쿠 피규어 #하츠네미쿠 (416,291) | 애니 피규어·굿즈 신제품 정보 쇼츠 |
| KR21 | [가챠팍_GachaPark](https://www.youtube.com/channel/UCSi6H5VOf0p32woHTnoF2sg) | 2025-04-26 | 6,990 | 74 | 5,894,158 | 무얼굴(손) | 쪼끄만 게 32만원?? 5,300원 프랑키랑 60배 차이 나는… (157,867) | 가격 차이 비교 피규어 리뷰 |
| KR22 | [히비가챠 HeebiGacha](https://www.youtube.com/channel/UCNueDILNrtHm3PLzD439zvg) | 2021-11-13 | 14,300 | 1,020 | 13,391,819 | 무얼굴 | 치이카와 멜론!? (127,597) | 치이카와·산리오 굿즈 신상 속보 쇼츠 |
| KR23 | [덕질 레이더](https://www.youtube.com/channel/UC71CKyMziJTN4E8jU0vGh9g) | 2026-09-25 | 46 | 98 | 74,590 | 무얼굴 | 포켓몬GO 1월 카르본, 진화가 둘로 갈린다 (1,963) | 입고·품절·추첨·콜라보 정리 쇼츠(초신생) |
| KR24 | [힛토리](https://www.youtube.com/channel/UCxPLxxWojBc2Lk4nYm22WbQ) | 2019-01-07 | 174 | 24 | 66,947 | 무얼굴 | 최근 30일 없음 · “내 카드 어디서 팔아야 할까? 판매처·수수료 완전 비교!” (2026-07-25 · 11,701) | PSA·판매처·구매 가이드 |

## 3-2. 전체 채널 표 — 🌍 해외(영어권) 채널 (27곳)

| # | 채널 | 개설일 | 구독 | 영상 | 누적 조회 | 포맷 | 최근 30일 대표 영상(조회) | 가져올 소재 |
|---|---|---|---|---|---|---|---|---|
| EN1 | [Hustler's Math](https://www.youtube.com/channel/UCXBBkpBLgnT8eYttGnmSsgQ) | 2011-07-14 | 12,700 | 30 | 3,101,437 | 무얼굴 | Pokémon Scalpers Bet Everything on… (161,605) | 스캘퍼·리셀러 붕괴 서사 에세이 (30분) |
| EN2 | [Collector's Corner TCG](https://www.youtube.com/channel/UCH92NLGznIRpQxErnKm_ZHQ) | 2024-07-10 | 40,600 | 51 | 8,622,206 | 무얼굴 | How Pokémon's 30th Anniversary KIL… (149,250) | 30주년이 TCG를 망친 이유 시장 분석 |
| EN3 | [Danny Phantump](https://www.youtube.com/channel/UCcWWKSAKzPkwGCr7B7QJ1hA) | 2016-05-26 | 251,000 | 2,237 | 35,370,285 | 무얼굴 | The Rumor That Pokemon is NEVER Re… (124,310) | 포켓몬 카드 뉴스·루머 해설 |
| EN4 | [TwicebakedJake](https://www.youtube.com/channel/UC8FyZ-7SuPVVaoxpFOE5pvA) | 2019-08-07 | 164,000 | 1,218 | 40,033,808 | 얼굴 출연 | The Pokémon Hype Is OVER and Seale… (68,566) | 시장 핫/낫·주간 시장 토크 |
| EN5 | [Nostalgia Nomics](https://www.youtube.com/channel/UCkM148HlzrBtGgSABTfFsOA) | 2022-01-19 | 43,800 | 1,948 | 13,498,381 | 얼굴 출연 | The Pokemon Market COLLAPSE Will B… (33,549) | 시장 붕괴·투자자 파산 경고 |
| EN6 | [PokePulse](https://www.youtube.com/channel/UClCLxM7SnnnTww5OXIHmBeQ) | 2025-05-20 | 12,200 | 384 | 2,132,839 | 무얼굴 | Did Someone Just Fake a $660,000 P… (97,236) | 법적 분쟁·가품 스캔들 스토리텔링 |
| EN7 | [Kyra](https://www.youtube.com/channel/UCF1YpNo8_nkVw46o082TCSg) | 2024-12-18 | 53,300 | 189 | 8,144,980 | 얼굴 출연 | The Pokemon Investment Bubble Is F… (194,571) | 투자 버블 붕괴·리셀러 vs 컬렉터 |
| EN8 | [Phillips Collectibles](https://www.youtube.com/channel/UCDFqWkHUKWDMm590DopfCvg) | 2013-03-27 | 117,000 | 477 | 16,939,580 | 얼굴 출연 | We Have To Talk About The New Flow… (79,575) | 세트·투자 기회 분석 (호주) |
| EN9 | [PokeOz](https://www.youtube.com/channel/UCFmZ5FB5fC7YmyQ_qxXJgyA) | 2014-12-15 | 37,900 | 738 | 7,439,427 | 얼굴 출연 | We've Seen This Pokemon CRASH Befo… (22,240) | 포켓몬 투자·부스터박스 추천 |
| EN10 | [Poke Profit](https://www.youtube.com/channel/UCjwPb2h4UutMTtzlGw9xjrw) | 2024-02-20 | 16,900 | 807 | 4,419,939 | 무얼굴 | The BEST Pokemon Booster Boxes to … (15,433) | 포켓몬 투자·박스 추천 (캐나다) |
| EN11 | [Ptcgradio](https://www.youtube.com/channel/UCnwlWgbcxwpsnB7LtOL1kPg) | 2013-07-09 | 172,000 | 8,167 | 74,324,653 | 무얼굴 | The Complete Pokémon TCG Release S… (28,481) | 발매 일정 총정리·신제품 뉴스 |
| EN12 | [PULLPUNK](https://www.youtube.com/channel/UCHvH2mGmVO1xHA2Wg0JPUSg) | 2026-03-20 | 2,350 | 120 | 2,788,154 | 무얼굴 | Top 50 Most Expensive Lugia Pokémo… (17,094) | Top 50 최고가 카드 랭킹 |
| EN13 | [Team Rocket Joey](https://www.youtube.com/channel/UCFaG10hKSZGJknkLZp07hJA) | 2020-11-05 | 19,500 | 1,282 | 4,807,558 | 얼굴 출연(2인) | Pokemon Resellers Are In FULL BLOW… (36,729) | 리셀러 공황·절판 루머 해설 |
| EN14 | [Pokemonsta](https://www.youtube.com/channel/UCsXk7hCn6jvstQ1QgHLrgBQ) | 2018-08-16 | 7,830 | 229 | 1,121,242 | 얼굴 출연 | I Tried Selling Pokémon Cards in a… (43,054) | 하락장에서 카드 팔기 실험 |
| EN15 | [Treasure Theory💎](https://www.youtube.com/channel/UCHrFeKO0lgKBU66wOdBDzmg) | 2025-02-23 | 11,600 | 256 | 5,521,286 | 무얼굴 | The One Piece TCG Is Facing 3 SERI… (47,094) | 원피스 TCG 시장 문제점 분석 |
| EN16 | [Kaizoku Ice TCG](https://www.youtube.com/channel/UCdwSgmcazXtn2pNOaiIpmZw) | 2025-02-06 | 14,100 | 329 | 2,794,354 | 얼굴 출연 | I've NEVER Seen a One Piece TCG Co… (18,298) | 원피스 TCG 신세트·리크·시장 |
| EN17 | [Skypiea Deals](https://www.youtube.com/channel/UCXC-o7Quov6Vg4ri_t2UDPg) | 2023-04-04 | 1,180 | 47 | 379,460 | 무얼굴 | OP-18's top cards, one week later … (21,917) | 원피스 카드 일일 시세 쇼츠 |
| EN18 | [Just For Kicks Collectables](https://www.youtube.com/channel/UCmPzHgdbN6jRQARd7cjhcSQ) | 2025-12-22 | 61,900 | 193 | 127,596,666 | 얼굴 출연(스킷) | My Solution To Pokemon Scalping #s… (964,613) | 스캘핑·시장 붕괴 풍자 스킷 쇼츠 |
| EN19 | [It Was Never A Phase Cards](https://www.youtube.com/channel/UCePvxCHy42gdfsFvNDBRQdQ) | 2023-03-16 | 53,300 | 1,494 | 10,835,174 | 라이브(얼굴 미확인) | Pokemon Center Queue LIVE NOW! Flo… (74,154) | 포켓몬센터 대기열·리스톡 속보 |
| EN20 | [tcgatl](https://www.youtube.com/channel/UCft1Lohxh2fdQPodXzVtVTw) | 2025-07-03 | 780 | 131 | 1,090,310 | 무얼굴 | HUGE Walmart Black Friday Pokémon … (1,790) | 월마트·베스트바이 드롭 속보 쇼츠 |
| EN21 | [Charmander Restocks](https://www.youtube.com/channel/UCjhBlFJt9JWw5xZ0kidJVzA) | 2026-04-26 | 209 | 164 | 191,542 | 무얼굴 | 🚨 NEW Pokémon Heroic Charge Tins R… (2,496) | 리스톡·신제품 info 쇼츠 |
| EN22 | [The Geoff Wilson Show](https://www.youtube.com/channel/UCKfTwBjV3WXBLSQDWJIgNEQ) | 2021-02-22 | 82,800 | 594 | 42,481,236 | 얼굴 출연 | Dealers and Breakers Are Getting A… (139,817) | 스포츠카드 시장·딜러 붕괴 분석 |
| EN23 | [NEO Cards & Comics](https://www.youtube.com/channel/UCkry0N3iMPzDLUBr24i4fcQ) | 2006-06-29 | 22,900 | 2,491 | 9,311,445 | 무얼굴 | PSA Brings Back Bulk Grading—but N… (24,162) | PSA 정책·그레이딩·시장 뉴스 |
| EN24 | [The Collector Files](https://www.youtube.com/channel/UCVOpkgVbedT6JHEQnEw3umA) | 2026-03-12 | 3,750 | 642 | 1,162,486 | 무얼굴 | Why Collectors Are Skipping the Ne… (9,975) | 스포츠카드 시장 분석·위조 비화 |
| EN25 | [Market Movers by Sports Card Investor](https://www.youtube.com/channel/UC3y-tzk-Gob0cIXTCG7SXVg) | 2021-02-22 | 73,600 | 371 | 9,880,692 | 얼굴 출연 | I Sold My Best Sports Cards to a C… (55,826) | 스포츠카드 시장 데이터·투자 |
| EN26 | [Pawn Goldmine](https://www.youtube.com/channel/UCbVDbDjyWlsysOm0DVznzqQ) | 2026-02-13 | 135,000 | 405 | 348,795,436 | 무얼굴(손) | The Rarest Funko Pop Ever? Seller … (6,164,425) | 희귀 굿즈·피규어·레고 감정 비화 |
| EN27 | [Zucco](https://www.youtube.com/channel/UCmgYEDk3A37BzjULXgSGFpw) | 2015-04-22 | 21,300 | 201 | 2,698,501 | 얼굴 출연 | I've Changed as a Figure Collector… (44,310) | 피규어 수집가 담론·컬렉션 관리 |

## 3-3. 전체 채널 표 — 🇯🇵 일본 채널 (16곳)

| # | 채널 | 개설일 | 구독 | 영상 | 누적 조회 | 포맷 | 최근 30일 대표 영상(조회) | 가져올 소재 |
|---|---|---|---|---|---|---|---|---|
| JP1 | [ポケカ最新情報研究所しょう](https://www.youtube.com/channel/UCWOlDtUPOSdtElhWP1C2y8Q) | 2023-06-04 | 16,300 | 712 | 22,389,826 | 무얼굴 | 12月14日のポケカ30thの最新情報がとんでもないことに... (786,080) | 매일 포켓카 최신정보·30주년 뉴스 |
| JP2 | [タイヘイ@サウスTV【遊戯王解説】](https://www.youtube.com/channel/UCdBU4qCDToP-H_ImP1kqkKg) | 2019-02-08 | 15,500 | 545 | 76,227,130 | 무얼굴 | ついにオシリスの天空竜が環境に！？ #遊戯王 #トレカ #yugio… (364,868) | 유희왕 환경·카드 고가 소식 1분 해설 |
| JP3 | [Hiro【ポケカ動画投稿】](https://www.youtube.com/channel/UCopeRzknvUe0anTrQxkKH8w) | 2011-12-19 | 50,600 | 1,573 | 47,928,060 | 무얼굴 | 【ポケカ】発売から1日後！完全版！『ハドウシーカー』全種価格ランキン… (54,276) | 발매 직후 전종 카드 가격 랭킹 |
| JP4 | [ポケラボ【ポケモンカード】](https://www.youtube.com/channel/UCWXgRhHfBO_asGnsk2w0JFw) | 2024-03-25 | 316 | 16 | 173,751 | 무얼굴 | 【ポケモンカード】30thやあのカードが大暴落!?素体やPSA10が… (41,230) | 대폭락 이유·고가 카드 분석 |
| JP5 | [ポケカ10秒ランキング【高騰速報】](https://www.youtube.com/channel/UCHJ6_fEr36SEJvINV8mHsQQ) | 2026-11-21 | 38 | 30 | 275,668 | 무얼굴 | ハドウシーカー高騰\|1週間で最大+30.6%【12/8】 #ポケカ… (47,603) | 10초 쇼츠로 매일 상승률 랭킹 |
| JP6 | [ポケカ相場ランキング](https://www.youtube.com/channel/UCqFRYUPqlOMgoBHK9puKWlQ) | 2026-08-26 | 1,090 | 155 | 1,121,281 | 무얼굴 | 【ポケカ相場】ミュウ 高額ランキングTOP15｜1位はいくら？ (23,394) | 전 카드 판매·매입가 일일 랭킹 |
| JP7 | [トレチャン　ポケカ再販・抽選・相場速報](https://www.youtube.com/channel/UCkm0w9KSvtH5ns-EskSPyfQ) | 2025-09-27 | 3,530 | 82 | 358,763 | 무얼굴 | 【ポケカ再販】12/18(金) 30周年パックは夜のローソンでも買え… (13,219) | 재판매·추첨·시세 속보 (로손/세븐) |
| JP8 | [バナナの趣味チャンネル](https://www.youtube.com/channel/UC9a5hHr1RY39qKSeSijOGcQ) | 2021-08-03 | 8,050 | 145 | 2,123,789 | 무얼굴 | 【ポケカ】鬼気迫る状況！！30th一斉に高騰！ただ、間も無く崩壊が始… (36,095) | 30주년 고가·재판매 추첨 긴급 해설 |
| JP9 | [たすくTV / ポケカ相場分析](https://www.youtube.com/channel/UCaN_CRKaeTh1zgsC3ukzkWg) | 2023-05-28 | 9,110 | 272 | 2,449,469 | 무얼굴 | 【ポケカ 30th】25周年『MレックウザEX』の高騰を忘れるな！ … (37,537) | 고가 카드 역사·매수 순서 분석 |
| JP10 | [ショウキ【ポケカコレクション投資】](https://www.youtube.com/channel/UCqd-rIO43uX68XpJYM1xCzQ) | 2023-01-26 | 103,000 | 2,704 | 20,522,435 | 무얼굴 | 【ポケモンカード】美品は5,200円→PSA10は85,000円で取… (12,852) | 5년 실록·PSA 시세·투자 |
| JP11 | [つむぎのフィギュア紹介ch](https://www.youtube.com/channel/UC7m_0WpCmafwB2brVGG9bmw) | 2025-03-08 | 10,800 | 1,762 | 15,236,235 | 무얼굴 | 【初日相場】 アベンジャーズ  ドゥームズデイ ハッピーくじ MAR… (26,516) | 이치방쿠지 첫날 시세 30초 쇼츠 |
| JP12 | [くじっクス](https://www.youtube.com/channel/UC_vvtJjJxSuMeQOe4jcIuoA) | 2026-04-23 | 290 | 90 | 184,979 | 무얼굴 | 【全ラインナップ】一番くじ ホロライブ ～Fairy tale St… (12,389) | 이치방쿠지 상품별 시세 데이터 랭킹 |
| JP13 | [こんちきちゃんねる](https://www.youtube.com/channel/UCEHIwr-FpK9uU8Ml_XkQabw) | 2023-04-20 | 4,790 | 5,987 | 6,203,111 | 무얼굴 | 【一番くじ 5日目相場】A賞･B賞[2体セット]が急上昇！大きく価格… (2,999) | 이치방쿠지 날짜별 시세 그래프 해설 |
| JP14 | [トレギャラ: ポケカ相場を、まるごと](https://www.youtube.com/channel/UCgaNMRsFTo-eA8Qb_2Ysnig) | 2026-10-20 | 40 | 90 | 69,582 | 무얼굴 | 昨日一日で最も値上がりしたカードは？｜ポケカ相場 12月1日 (1,164) | 매일 상승·하락 카드 30초 쇼츠 |
| JP15 | [【相場のその先へ】ポケカ相場研究室](https://www.youtube.com/channel/UCxw6reQCDBwE3mLH9qnuJ3w) | 2026-05-09 | 387 | 420 | 357,832 | 무얼굴 | 【PSA10実売】レックウザGX +28,010円（SSR）｜値上が… (2,300) | PSA 실거래·상승액 TOP30 데이터 분석 |
| JP16 | [ひかくハッピー](https://www.youtube.com/channel/UCh_jbRwchGOaBX8NwBdHXnA) | 2024-06-14 | 3,800 | 5,035 | 10,386,539 | 무얼굴 | 【初動】MVB1【発売日 価格相場TOP30】ザ・ダーク・サイド・オ… (4,562) | 발매일 가격 시세 TOP30 |

## 4. 채널별 상세

### 🇰🇷 국내 채널 상세

#### KR1. 카드진 (@카드진) — [KR1 채널 링크](https://www.youtube.com/channel/UCo3NLjNjKene-TR2fTupz3A)
- **개설** 2026-11-25 · **구독** 553 · **영상** 77편 · **누적 조회** 672,288회
- **최근 30일 업로드** 40편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 4,143회
- **포맷** 무얼굴 — 카드 사진+큰 자막 썸네일 · 35~48초 쇼츠 / 5분대 롱폼
- **후킹 포인트** 기준 모델. 비싼 카드 비화+발매 소식 40초 쇼츠, 5분 롱폼
- **대표 영상**:
  1. [이름 옆 별 하나가 22억 원을 만든 포켓몬카드](https://www.youtube.com/watch?v=2dCNG9YSbB0) — 44초 · 38,686회 · 2026-12-11
  2. [엑스레이로 속을 본 포켓몬카드 상자가 15억 ㄷㄷ](https://www.youtube.com/watch?v=HSw80Sn-4x8) — 40초 · 31,804회 · 2026-12-12
  3. [발매 나흘 만에 67만 원 찍은 포켓몬카드 상자, 지금은...](https://www.youtube.com/watch?v=RzAhYbacLxg) — 35초 · 14,993회 · 2026-12-10

#### KR2. 폴카드 (@for_card_shop) — [KR2 채널 링크](https://www.youtube.com/channel/UCRfp79clZ-ugRxaYhcb77Yg)
- **개설** 2026-11-21 · **구독** 87 · **영상** 119편 · **누적 조회** 117,933회
- **최근 30일 업로드** 40편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 1,005회
- **포맷** 무얼굴 — 애니풍 일러스트+카드 이미지+자막 · 30초대 쇼츠 / 3~6분 롱폼
- **후킹 포인트** 시세·경매·발매 일정 쇼츠+롱폼 데일리 포맷
- **대표 영상**:
  1. [포켓몬 영화 특전 카드, 역대 시세 TOP 10 | 300만명이 공짜로 받은 카드는 지금 얼마?](https://www.youtube.com/watch?v=gDY3Dw2-efY) — 5분 43초 · 10,548회 · 2026-12-11
  2. [12월 카드쇼 어디 가지? | 입장만 해도 무료 오리파 vs 오리파 없는 카드쇼, 5곳 총정리](https://www.youtube.com/watch?v=FU7KaHdiUQU) — 6분 09초 · 4,496회 · 2026-12-10
  3. [포켓몬카드 30주년 박스 석 달 성적표 | 박스는 2.5배, 카드는 반값 아래인 이유](https://www.youtube.com/watch?v=6ATmjXXfHOU) — 4분 03초 · 2,891회 · 2026-12-09

#### KR3. 팩토코리아 (@팩토코리아_0) — [KR3 채널 링크](https://www.youtube.com/channel/UCSqwefmhmtzCfEMMV_OrmVg)
- **개설** 2024-09-12 · **구독** 11,100 · **영상** 72편 · **누적 조회** 74,869회
- **최근 30일 업로드** 40편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 1,034회
- **포맷** 무얼굴 — 카드 실물 사진+자막 · 5분대 해설 롱폼 / 20초 쇼츠
- **후킹 포인트** 일본판 실거래가 기반 신작 시세·카드 이야기 5분 해설
- **대표 영상**:
  1. [한 장에 1,939만 원, 릴리에 카드는 왜 비쌀까?](https://www.youtube.com/watch?v=7EDBAvJXjr8) — 5분 23초 · 3,473회 · 2026-12-17
  2. [5년 전 25주년 박스, 지금은 10배?](https://www.youtube.com/watch?v=MY8VvE93OIo) — 5분 21초 · 2,808회 · 2026-12-18
  3. [8천 원 세트 속 루피, 지금 얼마? #shorts](https://www.youtube.com/watch?v=Gg_myQrUjDs) — 19초 · 1,871회 · 2026-12-11

#### KR4. 골든아카이브 (@골든아카이브공식) — [KR4 채널 링크](https://www.youtube.com/channel/UC6R0RUsUUPS5vTP9cpSDaPw)
- **개설** 2026-08-18 · **구독** 2,500 · **영상** 56편 · **누적 조회** 7,041,156회
- **최근 30일 업로드** 15편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 11,646회
- **포맷** 무얼굴 — 카드 배경+텍스트 타이포 · 36~52초 쇼츠
- **후킹 포인트** 희귀한 이유·가품 주의 50초 비화형
- **대표 영상**:
  1. [최강의 신 3마리가 희귀한 이유](https://www.youtube.com/watch?v=Iti3YP57FyI) — 50초 · 98,638회 · 2026-12-04
  2. [포켓몬 카드 뒷면이 진짜여도 속는 이유 조심하세요](https://www.youtube.com/watch?v=fbKD7zm84WM) — 50초 · 93,321회 · 2026-11-21
  3. [가위바위보로 얻을 수 있었던 이 카드가 희귀한 진짜 이유?](https://www.youtube.com/watch?v=KyY7xQCSeNc) — 52초 · 65,690회 · 2026-11-20

#### KR5. 파란얼룩 (@파란-얼룩) — [KR5 채널 링크](https://www.youtube.com/channel/UCixuZXgS_CXZntE3FqAn8tA)
- **개설** 2024-11-04 · **구독** 7,940 · **영상** 129편 · **누적 조회** 13,798,982회
- **최근 30일 업로드** 25편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 47,233회
- **포맷** 무얼굴 — 게임풍 배경+카드 퀴즈 · 30초 쇼츠
- **후킹 포인트** 포켓몬카드 가격 맞히기 퀴즈 쇼츠
- **대표 영상**:
  1. [포켓몬카드 라프라스 가격퀴즈!](https://www.youtube.com/watch?v=A3Np7xqptw4) — 30초 · 174,283회 · 2026-11-30
  2. [포켓몬카드 마기라스 가격퀴즈!](https://www.youtube.com/watch?v=NvSSPYZo_Tg) — 30초 · 110,442회 · 2026-12-01
  3. [포켓몬카드 가디안 가격퀴즈!](https://www.youtube.com/watch?v=OeMsxDOzB1I) — 30초 · 103,126회 · 2026-11-24

#### KR6. MTR LABS (@mtrlabs) — [KR6 채널 링크](https://www.youtube.com/channel/UCPuNGXqPrIL6HD14u9j0bxA)
- **개설** 2026-05-27 · **구독** 514 · **영상** 63편 · **누적 조회** 323,983회
- **최근 30일 업로드** 8편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 1,641회
- **포맷** 무얼굴(손·장비) — 정품/가품 슬랩 비교 사진 · 1~19분 실험·해설
- **후킹 포인트** 정품·가품 구별, PSA 가품, 카드 부업 실측
- **대표 영상**:
  1. [PSA 가품, 이제 홀로그램까지 복제합니다! 포켓몬카드 정품 구별법(+구독자이벤트)](https://www.youtube.com/watch?v=uNFr6cpa38E) — 9분 17초 · 13,618회 · 2026-11-28
  2. [포켓몬카드 부업 한 달, 매출 110만 원! 그런데 남은 건?｜스마트스토어 현실 후기](https://www.youtube.com/watch?v=zMTrnJt3fD0) — 19분 29초 · 6,143회 · 2026-12-18
  3. [PSA 가품, 이제 홀로그램까지 복제합니다. 절대 안심하지 마세요!  #포켓몬카드 #포켓몬 #mtrlabs](https://www.youtube.com/watch?v=yNgUPvtiqms) — 52초 · 4,743회 · 2026-11-28

#### KR7. 탑로더 (@toploader7) — [KR7 채널 링크](https://www.youtube.com/channel/UChCirUJnGlB-S9MAnKC-22Q)
- **개설** 2017-06-02 · **구독** 3,070 · **영상** 23편 · **누적 조회** 239,029회
- **최근 30일 업로드** 0편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 —
- **포맷** 무얼굴(손) — 카드·박스 실물 클로즈업 · 4~7분 해설
- **후킹 포인트** 정가 구매 루트·박스 분석·시세 읽는 법
- **대표 영상**:
  1. [일본판 포켓몬 박스, 비닐 있어도 믿으면 안 되는 이유](https://www.youtube.com/watch?v=NpZQFyv19Fg) — 6분 34초 · 67,464회 · 2026-06-07
  2. [포켓몬 카드 30주년 박스 완벽 분석: 정가로 사는 루트 3가지 정리 (2026년 9월 발매)](https://www.youtube.com/watch?v=wVyr7wEg8HI) — 7분 34초 · 43,200회 · 2026-05-24
  3. [D-95 | 포켓몬 30주년 박스 아마존재팬 응모, 지금 안 하면 늦습니다](https://www.youtube.com/watch?v=Jrx3ww6R0Xo) — 6분 51초 · 22,310회 · 2026-06-13

#### KR8. 카드 시세 연구소 | 원피스·포켓몬 (@cardprice_kr) — [KR8 채널 링크](https://www.youtube.com/channel/UCcyAHqzj_NRPV37SheZ4JoA)
- **개설** 2008-05-15 · **구독** 211 · **영상** 88편 · **누적 조회** 46,143회
- **최근 30일 업로드** 40편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 227회
- **포맷** 무얼굴 — 카드+숫자 텍스트 · 17초 쇼츠 / 5분 주간 결산
- **후킹 포인트** 주간 시세 결산 롱폼+일일 급등 쇼츠
- **대표 영상**:
  1. [827%는 8일 갔다 | 12월 2주차 카드 시세 결산 (원피스·포켓몬·유희왕)](https://www.youtube.com/watch?v=SVhIwahTC8U) — 5분 09초 · 1,256회 · 2026-12-13
  2. [메가 리자몽 X 72만 원 vs Y 26만 원?! 기본판은 Y가 더 비쌌는데 최고가 역전](https://www.youtube.com/watch?v=pNUP2UOZMLw) — 18초 · 1,053회 · 2026-12-16
  3. [메가 팬텀 ex 3만 8천 원짜리가 464만 원?! 같은 팬텀 121배](https://www.youtube.com/watch?v=W6OD4hA2frA) — 17초 · 1,047회 · 2026-12-10

#### KR9. 카드백과 (@카드백과) — [KR9 채널 링크](https://www.youtube.com/channel/UCMdbtIFUdzGLeVhK4C8yJzA)
- **개설** 2023-12-10 · **구독** 99 · **영상** 20편 · **누적 조회** 56,808회
- **최근 30일 업로드** 7편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 1,759회
- **포맷** 무얼굴 — 카드 이미지+텍스트 · 1~10분 분석
- **후킹 포인트** 지금이 저점일까·한글판 반값 투자 분석
- **대표 영상**:
  1. [포켓몬 카드, 지금이 저점일까?](https://www.youtube.com/watch?v=Yn6ck6Yub0Q) — 7분 32초 · 18,177회 · 2026-12-07
  2. [원피스 카드, 포켓몬처럼 반토막 날까?](https://www.youtube.com/watch?v=EtXb0cn97r0) — 8분 09초 · 8,263회 · 2026-12-10
  3. [포켓몬 카드 한글판이 일본판의 반값, 사도 될까?](https://www.youtube.com/watch?v=svmhrUNWjs0) — 9분 42초 · 5,555회 · 2026-12-15

#### KR10. 오늘도카드깡 (@오늘도카드깡) — [KR10 채널 링크](https://www.youtube.com/channel/UCbSYBWKdHGGf-IvnskFG6fg)
- **개설** 2026-06-29 · **구독** 388 · **영상** 49편 · **누적 조회** 222,712회
- **최근 30일 업로드** 9편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 2,460회
- **포맷** 무얼굴 — 박스 사진+텍스트 · 1.5~10분 브이로그·해설
- **후킹 포인트** 카드 판매·수입·박스팔이 수익 구조 실화
- **대표 영상**:
  1. [망해가는 포켓몬카드 박스팔이의 회생 방안](https://www.youtube.com/watch?v=LjLxRpiDzfk) — 9분 42초 · 4,010회 · 2026-12-13
  2. [쌀먹하려고 일본에서 포켓몬카드 떼 왔습니다｜첫 수입 박스 4종 판매](https://www.youtube.com/watch?v=xsQ2hPvuM1c) — 1분 26초 · 3,798회 · 2026-12-03
  3. [포켓몬카드 5년 투자, 비싼 북미판을 사야 할까?](https://www.youtube.com/watch?v=_zoPQFCv834) — 4분 46초 · 3,446회 · 2026-11-20

#### KR11. TCG샵 사람들 (@kindleshop3960) — [KR11 채널 링크](https://www.youtube.com/channel/UCbSbvCngymnA1II0VZBrwkQ)
- **개설** 2016-07-24 · **구독** 1,310 · **영상** 120편 · **누적 조회** 369,676회
- **최근 30일 업로드** 2편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 5,611회
- **포맷** 얼굴 출연 — 매장 배경+진행자 토크 · 5~6분
- **후킹 포인트** TCG샵 사장의 업계·창업 인사이트
- **대표 영상**:
  1. [카드샵은 호황인데, 내년엔 버티기 어려운 사람이 많을 것 같습니다.](https://www.youtube.com/watch?v=o6XDwPNKzMM) — 5분 01초 · 7,188회 · 2026-12-11
  2. [TCG샵 창업 상담 31명 중 단 2명만 창업한 이유](https://www.youtube.com/watch?v=jwnmzCxIgz4) — 5분 57초 · 4,035회 · 2026-11-27

#### KR12. 포켓깨비 (@pokeggaebi) — [KR12 채널 링크](https://www.youtube.com/channel/UCloccbjO6NWgNQDA2s_RPDw)
- **개설** 2020-04-24 · **구독** 173 · **영상** 14편 · **누적 조회** 5,871회
- **최근 30일 업로드** 11편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 329회
- **포맷** 무얼굴 — 매장 입고 제품 사진+텍스트 · 20~40초 쇼츠
- **후킹 포인트** 롯데마트 입고·품절·재입고 소식 쇼츠
- **대표 영상**:
  1. [🚨 12월 5일 롯데마트 포켓몬 카드 입고 소식! 30주년 박스는 미입고](https://www.youtube.com/watch?v=i3ERB492EUI) — 21초 · 1,477회 · 2026-12-04
  2. [🚨 12월 12일 롯데마트 포켓몬카드 입고 소식! 30주년 박스는 미입고](https://www.youtube.com/watch?v=T32ztcfyAYQ) — 22초 · 1,310회 · 2026-12-11
  3. [🚨 12월 19일 롯데마트 포켓몬카드 입고 소식! 테라스탈페스타 재입고! 30주년 박스는 미입고!](https://www.youtube.com/watch?v=h_mTmfuEOwQ) — 21초 · 1,257회 · 2026-12-18

#### KR13. PokéTick | 포케틱 (@poketick1) — [KR13 채널 링크](https://www.youtube.com/channel/UC_PAFwY0NV4yXPHrwccbeSw)
- **개설** 2026-11-19 · **구독** 6 · **영상** 28편 · **누적 조회** 23,204회
- **최근 30일 업로드** 25편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 772회
- **포맷** 무얼굴 — 카드+차트 텍스트 · 30초 쇼츠 / 4분
- **후킹 포인트** 카드·박스 시세 차트 추적
- **대표 영상**:
  1. [포켓몬 30년 아트북 발매, BOOK1·2·3 뭐가 다를까?](https://www.youtube.com/watch?v=63bi0y1rJW8) — 3분 51초 · 2,679회 · 2026-12-18
  2. [6,458円 찍었던 뮤츠ex SAR, 지금은 얼마?](https://www.youtube.com/watch?v=trARveaL6Q4) — 31초 · 1,398회 · 2026-11-25
  3. [8,814円 찍었던 30th 복각 팬텀, 지금은 얼마?](https://www.youtube.com/watch?v=h8kyTgfK8ZE) — 31초 · 1,295회 · 2026-11-22

#### KR14. 포카츄 (@포카츄-v6f) — [KR14 채널 링크](https://www.youtube.com/channel/UC-XRoYFSc-dI5kJJtqUzBwA)
- **개설** 2026-05-27 · **구독** 182 · **영상** 367편 · **누적 조회** 296,607회
- **최근 30일 업로드** 40편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 390회
- **포맷** 무얼굴 — 카드 이미지+텍스트 · 11~19초 쇼츠
- **후킹 포인트** 시대별 시세·가격 퀴즈 10~19초 쇼츠
- **대표 영상**:
  1. [아르세우스 카드, 지금 얼마일까? 시대별 시세](https://www.youtube.com/watch?v=iRsqS6zxN_8) — 11초 · 1,652회 · 2026-12-11
  2. [가디안 카드, 지금 얼마일까? 시대별 시세](https://www.youtube.com/watch?v=5sN-Y0qU0fY) — 14초 · 1,090회 · 2026-12-19
  3. [흑염의 지배자 카드 시세 TOP5 (한글판·일본판 기준)](https://www.youtube.com/watch?v=JbpKTxSJ8VM) — 19초 · 1,047회 · 2026-12-13

#### KR15. 포켓카 (@pokemoncardcar) — [KR15 채널 링크](https://www.youtube.com/channel/UC3WIlxfz8iUCgVv2hdUwWoA)
- **개설** 2025-12-28 · **구독** 751 · **영상** 46편 · **누적 조회** 568,594회
- **최근 30일 업로드** 10편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 348회
- **포맷** 무얼굴 — 카드+텍스트 · 18~36초 쇼츠
- **후킹 포인트** 가짜 구별·카드 비화 쇼츠
- **대표 영상**:
  1. [포켓몬 카드 30년 중 단 30장만 뽑힌 이유](https://www.youtube.com/watch?v=VODSng5fgF4) — 36초 · 2,162회 · 2026-12-14
  2. [수백만 원짜리 PSA 카드, 이렇게 보관하세요](https://www.youtube.com/watch?v=ZXmitPFUCCA) — 21초 · 1,847회 · 2026-11-20
  3. [5년마다 어김없이 복각되는 카드 #포켓몬카드 #포켓몬](https://www.youtube.com/watch?v=hDvP4NgLdWE) — 27초 · 376회 · 2026-12-14

#### KR16. 원팩tv (@원팩tv) — [KR16 채널 링크](https://www.youtube.com/channel/UCmNebt-mYo1vLRBhhmTs1pw)
- **개설** 2025-09-21 · **구독** 415 · **영상** 112편 · **누적 조회** 199,442회
- **최근 30일 업로드** 9편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 322회
- **포맷** 무얼굴 — 팩·카드 사진+텍스트 · 15~40초 쇼츠
- **후킹 포인트** 신팩 선행발매·구성 정리 속보 쇼츠
- **대표 영상**:
  1. [12월 18일 신팩 파동시커 선행발매! MUR·SAR 정리🔥 #포켓몬카드 #파동시커 #포켓몬카드깡 #메가루카리오 #메가루카리오z #mur](https://www.youtube.com/watch?v=_ISPSLCX4E8) — 19초 · 1,482회 · 2026-12-10
  2. [42억짜리 포켓몬카드?! 팩 까선 절대 못 구하는 초희귀 카드 TOP 3🔥 #포켓몬카드 #트로피피카츄 #포켓몬카드시세 #shorts #프로모카드 #제일비싼](https://www.youtube.com/watch?v=kfeXRgnmx30) — 37초 · 1,282회 · 2026-12-10
  3. [오늘 발매! 55,000원 스페셜 덱 세트 MEGA, 프로모 카드는 없습니다 #포켓몬카드 #스페셜덱세트MEGA #shorts #포켓몬카드추천 #포켓몬카드입문 #포켓몬카드거래](https://www.youtube.com/watch?v=neOqcIicdO8) — 24초 · 1,123회 · 2026-12-11

#### KR17. 금빛박물관 (@금빛박물관) — [KR17 채널 링크](https://www.youtube.com/channel/UCs4f8RaoifppDDmuigMagQA)
- **개설** 2012-11-06 · **구독** 554 · **영상** 50편 · **누적 조회** 88,300회
- **최근 30일 업로드** 27편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 1,316회
- **포맷** 무얼굴(손) — 카드 실물 클로즈업 · 24~50초 쇼츠
- **후킹 포인트** 희귀 카드 비화·PSA 감정 중단 뉴스
- **대표 영상**:
  1. [2004년 한글판 포켓몬 팩, 22년 만에 개봉한 결과ㅋㅋ  #포켓몬 #포켓몬카드](https://www.youtube.com/watch?v=73en-0IT6r8) — 24초 · 7,776회 · 2026-12-09
  2. [북두의 권 작가가 그린 포켓몬 카드?! 파동시커 맥실러](https://www.youtube.com/watch?v=_2lSl7A0rgQ) — 39초 · 4,608회 · 2026-11-25
  3. [이 포켓몬 카드, PSA 감정이 중단됐습니다｜영문판 메가 하이퍼레어](https://www.youtube.com/watch?v=eL-V-KRB_aA) — 49초 · 3,358회 · 2026-11-27

#### KR18. 유감독 (@2.u.0) — [KR18 채널 링크](https://www.youtube.com/channel/UCbs5PGhSSkpxg1Ak0MIAESw)
- **개설** 2015-01-23 · **구독** 73,300 · **영상** 284편 · **누적 조회** 22,680,484회
- **최근 30일 업로드** 11편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 13,995회
- **포맷** 얼굴 출연 — 현장 취재 다큐 · 20~30분 롱폼
- **후킹 포인트** 오리파 조작 의혹·가품 논란·서카페 취재 다큐
- **대표 영상**:
  1. [[오리파 의혹 1편] 포켓몬 1등 카드 위치가 바뀌었다? 직접 찾아간 국내 온라인 오리파 조작 의혹](https://www.youtube.com/watch?v=jKCEiSaUMPc) — 26분 44초 · 75,022회 · 2026-12-01
  2. [BRG, 믿고 맡겨도 될까? 가품 카드 논란부터 케이스 의혹까지 (원피스 레드망가 에이스 TCG카드)](https://www.youtube.com/watch?v=CrYvneRhaOY) — 22분 08초 · 60,169회 · 2026-12-04
  3. [왜 어른들이 포켓몬 카드에 열광할까? 직접 가봤습니다 [서울 카드 페스타 / 서카페]](https://www.youtube.com/watch?v=8GdmFRvszhc) — 28분 32초 · 52,358회 · 2026-11-20

#### KR19. CHOSIM (@chosim_dd) — [KR19 채널 링크](https://www.youtube.com/channel/UC75lZzaXiCn0EYTwg9MB5vg)
- **개설** 2015-06-12 · **구독** 439,000 · **영상** 1,402편 · **누적 조회** 70,823,622회
- **최근 30일 업로드** 4편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 2,694회
- **포맷** 얼굴 출연 — 진행자+카드 · 6~12분
- **후킹 포인트** 그레이딩 결과·등급 트렌드
- **대표 영상**:
  1. ["등급 결과 떴다!! 10점 잉어킹은 금색 왕관으로 꾸며 줬습니다"](https://www.youtube.com/watch?v=pZy2sRDLZWk) — 6분 11초 · 8,577회 · 2026-11-24
  2. ["2026년 가장 많이 등급 받은 카드, 1위는 의외였다"](https://www.youtube.com/watch?v=J8xePtdxUfA) — 6분 33초 · 2,886회 · 2026-12-09
  3. [디지몬 카드 신상 한 박스 깠더니! 시크릿이 너무 이쁜데요? (타임 스트레인저)](https://www.youtube.com/watch?v=mta2-AEnt0s) — 12분 07초 · 2,502회 · 2026-11-20

#### KR20. 애니캡슐 (@애니캡슐) — [KR20 채널 링크](https://www.youtube.com/channel/UCaeFhVIyL1mZORL6ZeFUP3g)
- **개설** 2025-06-27 · **구독** 10,400 · **영상** 186편 · **누적 조회** 45,377,736회
- **최근 30일 업로드** 11편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 172,955회
- **포맷** 무얼굴 — 애니 피규어 사진+텍스트 · 18~25초 쇼츠
- **후킹 포인트** 애니 피규어·굿즈 신제품 정보 쇼츠
- **대표 영상**:
  1. [중국을 노리고 만든 미쿠 피규어 #하츠네미쿠](https://www.youtube.com/watch?v=yaukecQcWlE) — 21초 · 416,291회 · 2026-12-08
  2. [회사 기술력을 갈아넣은 미쿠 피규어 #하츠네미쿠](https://www.youtube.com/watch?v=BNh8DN245N4) — 26초 · 393,682회 · 2026-12-05
  3. [출시 전부터 난리난 피규어 #퓨키가디스샷트릭](https://www.youtube.com/watch?v=qtVoOXEqId4) — 23초 · 370,003회 · 2026-12-14

#### KR21. 가챠팍_GachaPark (@가챠팍) — [KR21 채널 링크](https://www.youtube.com/channel/UCSi6H5VOf0p32woHTnoF2sg)
- **개설** 2025-04-26 · **구독** 6,990 · **영상** 74편 · **누적 조회** 5,894,158회
- **최근 30일 업로드** 2편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 96,539회
- **포맷** 무얼굴(손) — 피규어 비교 실물 리뷰 · 77~90초
- **후킹 포인트** 가격 차이 비교 피규어 리뷰
- **대표 영상**:
  1. [쪼끄만 게 32만원?? 5,300원 프랑키랑 60배 차이 나는 이유](https://www.youtube.com/watch?v=I5Hy4aQU9BM) — 1분 17초 · 157,867회 · 2026-11-29
  2. [50배 비싼 우솝 피규어, UV 쏘면 눈에서 '이게' 뜸   #lego  #onepiece](https://www.youtube.com/watch?v=9OuLG-7K9n4) — 1분 10초 · 35,212회 · 2026-12-19

#### KR22. 히비가챠 HeebiGacha (@heebigacha) — [KR22 채널 링크](https://www.youtube.com/channel/UCNueDILNrtHm3PLzD439zvg)
- **개설** 2021-11-13 · **구독** 14,300 · **영상** 1,020편 · **누적 조회** 13,391,819회
- **최근 30일 업로드** 18편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 10,985회
- **포맷** 무얼굴 — 굿즈 사진+텍스트 · 24~56초 쇼츠 / 30분대 브이로그
- **후킹 포인트** 치이카와·산리오 굿즈 신상 속보 쇼츠
- **대표 영상**:
  1. [치이카와 멜론!?](https://www.youtube.com/watch?v=e1Ra2f2s_cA) — 24초 · 127,597회 · 2026-12-04
  2. [12월에 캐리비안 베이를 간 이유… 치이카와 때문입니다ㅋㅋ](https://www.youtube.com/watch?v=NGCYCdZ98BE) — 33분 24초 · 44,428회 · 2026-12-04
  3. [치이카와가 감옥에 갇혔다?! 먼작귀 감옥 수세미 리뷰](https://www.youtube.com/watch?v=GiVeUZkQhWk) — 37초 · 32,451회 · 2026-12-15

#### KR23. 덕질 레이더 (@deokjil_radar) — [KR23 채널 링크](https://www.youtube.com/channel/UC71CKyMziJTN4E8jU0vGh9g)
- **개설** 2026-09-25 · **구독** 46 · **영상** 98편 · **누적 조회** 74,590회
- **최근 30일 업로드** 40편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 765회
- **포맷** 무얼굴 — 게임·공식 이미지+속보 텍스트 · 21~45초 쇼츠
- **후킹 포인트** 입고·품절·추첨·콜라보 정리 쇼츠(초신생)
- **대표 영상**:
  1. [포켓몬GO 1월 카르본, 진화가 둘로 갈린다](https://www.youtube.com/watch?v=dfvP7iwsUoc) — 22초 · 1,963회 · 2026-12-15
  2. [포켓몬GO 실버디, 타입을 17가지로 바꾼다](https://www.youtube.com/watch?v=pXecnZaTriY) — 29초 · 1,314회 · 2026-12-19
  3. [포켓몬GO 카르본, 레이드면 카디나르마인 이유](https://www.youtube.com/watch?v=ZCRSULt3wq8) — 21초 · 1,267회 · 2026-12-17

#### KR24. 힛토리 (@hittory_card) — [KR24 채널 링크](https://www.youtube.com/channel/UCxPLxxWojBc2Lk4nYm22WbQ)
- **개설** 2019-01-07 · **구독** 174 · **영상** 24편 · **누적 조회** 66,947회
- **최근 30일 업로드** 0편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 —
- **포맷** 무얼굴 — 카드·수수료 비교 표+텍스트 · 6~8분
- **후킹 포인트** PSA·판매처·구매 가이드
- **대표 영상**:
  1. [“내 카드 어디서 팔아야 할까? 판매처·수수료 완전 비교!”](https://www.youtube.com/watch?v=foiIwA8tbtY) — 7분 23초 · 11,701회 · 2026-07-25
  2. [PSA 그레이딩 15만원 시대, 이 카드 보낼까요? 안 보낼까요? (그레이딩 보내는 기준 정리)](https://www.youtube.com/watch?v=yC94ujZ8c3U) — 6분 05초 · 11,233회 · 2026-06-12
  3. [포켓몬카드 한국, 미국, 일본 어디박스 사야할까? 한미일 다까본 자의 솔직 비교](https://www.youtube.com/watch?v=E_aaHI25uHo) — 5분 54초 · 9,945회 · 2026-06-05

### 🌍 해외(영어권) 채널 상세

#### EN1. Hustler's Math (@hustlersmath) — [EN1 채널 링크](https://www.youtube.com/channel/UCXBBkpBLgnT8eYttGnmSsgQ)
- **개설** 2011-07-14 · **구독** 12,700 · **영상** 30편 · **누적 조회** 3,101,437회
- **최근 30일 업로드** 7편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 62,712회
- **포맷** 무얼굴 — 카툰 일러스트+차트 · 28~30분 에세이
- **후킹 포인트** 스캘퍼·리셀러 붕괴 서사 에세이 (30분)
- **대표 영상**:
  1. [Pokémon Scalpers Bet Everything on the 30th Anniversary. Then the Cards Crashed.](https://www.youtube.com/watch?v=9TWsQTIUhDU) — 28분 58초 · 161,605회 · 2026-12-04
  2. [Sneaker Resellers Collapsed First. Pokémon Scalpers Are Reading the Same Script.](https://www.youtube.com/watch?v=termgjW-vD0) — 29분 30초 · 119,370회 · 2026-12-11
  3. [What Pokémon Scalpers Can Actually Get for Delta Reign](https://www.youtube.com/watch?v=-GeCmbah37s) — 29분 46초 · 96,880회 · 2026-11-26

#### EN2. Collector's Corner TCG (@collectorscorner-tcg) — [EN2 채널 링크](https://www.youtube.com/channel/UCH92NLGznIRpQxErnKm_ZHQ)
- **개설** 2024-07-10 · **구독** 40,600 · **영상** 51편 · **누적 조회** 8,622,206회
- **최근 30일 업로드** 4편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 79,151회
- **포맷** 무얼굴 — 카드+큰 타이포 · 13~14분
- **후킹 포인트** 30주년이 TCG를 망친 이유 시장 분석
- **대표 영상**:
  1. [How Pokémon's 30th Anniversary KILLED the TCG](https://www.youtube.com/watch?v=pWuLJQ-NJVc) — 13분 18초 · 149,250회 · 2026-11-28
  2. [Pokémon Cards Are About to Change Forever](https://www.youtube.com/watch?v=pFBSr2oalfY) — 13분 54초 · 105,018회 · 2026-12-12
  3. [The Pokémon Card Back Is Wrong...](https://www.youtube.com/watch?v=VVk2wTjENpY) — 41초 · 53,285회 · 2026-12-12

#### EN3. Danny Phantump (@dannyphantump) — [EN3 채널 링크](https://www.youtube.com/channel/UCcWWKSAKzPkwGCr7B7QJ1hA)
- **개설** 2016-05-26 · **구독** 251,000 · **영상** 2,237편 · **누적 조회** 35,370,285회
- **최근 30일 업로드** 17편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 51,557회
- **포맷** 무얼굴 — 제품 이미지+큰 타이포 · 22~28분
- **후킹 포인트** 포켓몬 카드 뉴스·루머 해설
- **대표 영상**:
  1. [The Rumor That Pokemon is NEVER Reprinting the 30th Anniversary](https://www.youtube.com/watch?v=8mPPDXwC_K8) — 22분 16초 · 124,310회 · 2026-12-04
  2. [EVERYTHING Is About To Change](https://www.youtube.com/watch?v=3hZmwTwhBMQ) — 28분 22초 · 113,002회 · 2026-11-20
  3. [The Reality of Trying to Sell Pokemon Cards in 2027](https://www.youtube.com/watch?v=H3sznputzmY) — 26분 22초 · 106,782회 · 2026-12-11

#### EN4. TwicebakedJake (@twicebakedjake) — [EN4 채널 링크](https://www.youtube.com/channel/UC8FyZ-7SuPVVaoxpFOE5pvA)
- **개설** 2019-08-07 · **구독** 164,000 · **영상** 1,218편 · **누적 조회** 40,033,808회
- **최근 30일 업로드** 11편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 18,735회
- **포맷** 얼굴 출연 — 진행자+카드 · 7~12분
- **후킹 포인트** 시장 핫/낫·주간 시장 토크
- **대표 영상**:
  1. [The Pokémon Hype Is OVER and Sealed Is Next](https://www.youtube.com/watch?v=qESIjEcDu6Q) — 12분 28초 · 68,566회 · 2026-11-23
  2. [What's Hot & What's Not in The Current Pokemon Market!](https://www.youtube.com/watch?v=f2R6_TMiNS8) — 22분 · 51,244회 · 2026-12-07
  3. [30th Celebration Is Out Of Print! The Scalper Rumor Mill!](https://www.youtube.com/watch?v=GipWGyxdqXI) — 11분 18초 · 42,940회 · 2026-12-04

#### EN5. Nostalgia Nomics (@nostalgianomics) — [EN5 채널 링크](https://www.youtube.com/channel/UCkM148HlzrBtGgSABTfFsOA)
- **개설** 2022-01-19 · **구독** 43,800 · **영상** 1,948편 · **누적 조회** 13,498,381회
- **최근 30일 업로드** 40편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 3,023회
- **포맷** 얼굴 출연 — 매장 배경 진행자 · 15~25분
- **후킹 포인트** 시장 붕괴·투자자 파산 경고
- **대표 영상**:
  1. [The Pokemon Market COLLAPSE Will Be WORSE THAN EVER IMAGINED!](https://www.youtube.com/watch?v=FkknKUD2ERk) — 15분 52초 · 33,549회 · 2026-12-06
  2. [Pokemon Investors Begin To FILE BANKRUPTCY!](https://www.youtube.com/watch?v=gsPAi4GNltw) — 20분 01초 · 32,707회 · 2026-12-12
  3. [Pokemon Market HAS COLLAPSED UNDER MSRP!!!](https://www.youtube.com/watch?v=olLkq3zgxao) — 25분 05초 · 25,396회 · 2026-12-08

#### EN6. PokePulse (@pokepulse1) — [EN6 채널 링크](https://www.youtube.com/channel/UClCLxM7SnnnTww5OXIHmBeQ)
- **개설** 2025-05-20 · **구독** 12,200 · **영상** 384편 · **누적 조회** 2,132,839회
- **최근 30일 업로드** 4편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 22,420회
- **포맷** 무얼굴 — 슬랩·문서 이미지+텍스트 · 18~21분
- **후킹 포인트** 법적 분쟁·가품 스캔들 스토리텔링
- **대표 영상**:
  1. [Did Someone Just Fake a $660,000 Pokémon Card?](https://www.youtube.com/watch?v=rENp1AhByrg) — 17분 48초 · 97,236회 · 2026-12-11
  2. [He Claimed He Sold $350 Million in Fakes. Then Police Found Him Dead.](https://www.youtube.com/watch?v=V9BDdB93tC8) — 21분 28초 · 23,272회 · 2026-11-27
  3. [GameStop Is Coming for eBay… One Way or Another](https://www.youtube.com/watch?v=Wz3EPLGe7Uk) — 20분 39초 · 21,569회 · 2026-12-04

#### EN7. Kyra (@strawberryypokemon) — [EN7 채널 링크](https://www.youtube.com/channel/UCF1YpNo8_nkVw46o082TCSg)
- **개설** 2024-12-18 · **구독** 53,300 · **영상** 189편 · **누적 조회** 8,144,980회
- **최근 30일 업로드** 4편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 78,464회
- **포맷** 얼굴 출연 — 웹캠+차트 화면 · 20분
- **후킹 포인트** 투자 버블 붕괴·리셀러 vs 컬렉터
- **대표 영상**:
  1. [The Pokemon Investment Bubble Is Finally Bursting](https://www.youtube.com/watch?v=0JeZ7a1IHuA) — 20분 07초 · 194,571회 · 2026-11-29
  2. [Pokemon Reseller Vs Collector (GONE WRONG)](https://www.youtube.com/watch?v=kgUY3PvHCxQ) — 25분 36초 · 78,581회 · 2026-11-26
  3. [Pokemon Investors Are Falling For This AGAIN](https://www.youtube.com/watch?v=1pZKUXVpQMw) — 21분 20초 · 78,348회 · 2026-12-09

#### EN8. Phillips Collectibles (@phillips.collectibles) — [EN8 채널 링크](https://www.youtube.com/channel/UCDFqWkHUKWDMm590DopfCvg)
- **개설** 2013-03-27 · **구독** 117,000 · **영상** 477편 · **누적 조회** 16,939,580회
- **최근 30일 업로드** 12편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 39,436회
- **포맷** 얼굴 출연 — 시네마틱 카드 컷 · 13~15분
- **후킹 포인트** 세트·투자 기회 분석 (호주)
- **대표 영상**:
  1. [We Have To Talk About The New Flowing Fists Pokémon Set...](https://www.youtube.com/watch?v=PWLWvi85O5E) — 15분 14초 · 79,575회 · 2026-12-04
  2. [Why I'm Buying While Everyone Else Is Selling Pokémon Cards!](https://www.youtube.com/watch?v=nsaRdXxOuzE) — 12분 50초 · 66,673회 · 2026-11-29
  3. [The Most Insane Pokémon Card Buying Opportunities Are Here!](https://www.youtube.com/watch?v=WtSdJma2xxs) — 13분 58초 · 55,947회 · 2026-11-20

#### EN9. PokeOz (@pokeoz91) — [EN9 채널 링크](https://www.youtube.com/channel/UCFmZ5FB5fC7YmyQ_qxXJgyA)
- **개설** 2014-12-15 · **구독** 37,900 · **영상** 738편 · **누적 조회** 7,439,427회
- **최근 30일 업로드** 13편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 12,784회
- **포맷** 얼굴 출연 — 진행자+카드 · 14~20분
- **후킹 포인트** 포켓몬 투자·부스터박스 추천
- **대표 영상**:
  1. [We've Seen This Pokemon CRASH Before!](https://www.youtube.com/watch?v=j0IduO0kHyI) — 14분 14초 · 22,240회 · 2026-11-24
  2. [A HUGE Opportunity in Pokemon? 6 Sets Are About To Rotate 🎡](https://www.youtube.com/watch?v=_BWEJY4UxBQ) — 16분 22초 · 20,213회 · 2026-12-03
  3. [The BEST Value Pokemon Booster Boxes RIGHT NOW 📈](https://www.youtube.com/watch?v=CYOT0lN7P18) — 20분 29초 · 18,185회 · 2026-11-27

#### EN10. Poke Profit (@pokeprofit) — [EN10 채널 링크](https://www.youtube.com/channel/UCjwPb2h4UutMTtzlGw9xjrw)
- **개설** 2024-02-20 · **구독** 16,900 · **영상** 807편 · **누적 조회** 4,419,939회
- **최근 30일 업로드** 18편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 7,150회
- **포맷** 무얼굴 — 카드 그리드+텍스트 · 20~44분
- **후킹 포인트** 포켓몬 투자·박스 추천 (캐나다)
- **대표 영상**:
  1. [The BEST Pokemon Booster Boxes to BUY in 2027](https://www.youtube.com/watch?v=Bkanco3cNw8) — 44분 24초 · 15,433회 · 2026-11-20
  2. [The Pokemon Market Reality People Keep Ignoring](https://www.youtube.com/watch?v=MhAbZCVj9a4) — 19분 23초 · 14,324회 · 2026-12-09
  3. [The BEST Elite Trainer Box to BUY in 2027](https://www.youtube.com/watch?v=JWS9DOf9egY) — 33분 05초 · 11,806회 · 2026-11-26

#### EN11. Ptcgradio (@ptcgradio) — [EN11 채널 링크](https://www.youtube.com/channel/UCnwlWgbcxwpsnB7LtOL1kPg)
- **개설** 2013-07-09 · **구독** 172,000 · **영상** 8,167편 · **누적 조회** 74,324,653회
- **최근 30일 업로드** 40편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 6,211회
- **포맷** 무얼굴 — 제품 사진·일정 슬라이드 · 12~14분
- **후킹 포인트** 발매 일정 총정리·신제품 뉴스
- **대표 영상**:
  1. [The Complete Pokémon TCG Release Schedule! Every Product Coming! (Pokemon TCG Buyer's Guide)](https://www.youtube.com/watch?v=WuWMOQojGQI) — 12분 29초 · 28,481회 · 2026-12-03
  2. [Good Times are Ending for 30th Celebration! Prices are ALL Starting to Rise! (Pokemon TCG News)](https://www.youtube.com/watch?v=ht5hhPMBizE) — 11분 39초 · 18,348회 · 2026-12-05
  3. [The Best Pokémon TCG Decks with Flowing Fists Legal! New Meta! Lucario Z Tier 1!? (Pokemon TCG News)](https://www.youtube.com/watch?v=nLjp0NbR_2U) — 13분 56초 · 17,660회 · 2026-12-07

#### EN12. PULLPUNK (@pull-punk) — [EN12 채널 링크](https://www.youtube.com/channel/UCHvH2mGmVO1xHA2Wg0JPUSg)
- **개설** 2026-03-20 · **구독** 2,350 · **영상** 120편 · **누적 조회** 2,788,154회
- **최근 30일 업로드** 30편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 4,603회
- **포맷** 무얼굴 — 카드 나열+랭킹 텍스트 · 3~5분
- **후킹 포인트** Top 50 최고가 카드 랭킹
- **대표 영상**:
  1. [Top 50 Most Expensive Lugia Pokémon Cards! November 2026 pokemon TCG](https://www.youtube.com/watch?v=1a6NOzpsbnI) — 3분 01초 · 17,094회 · 2026-11-26
  2. [Top 50 Most Expensive English Charizard Pokémon Cards! December 2026](https://www.youtube.com/watch?v=_AAS30kxjS0) — 3분 01초 · 16,865회 · 2026-12-10
  3. [30th Celebration Prices After 10 Weeks! How Much Are They Now? November 2026 Pokemon TCG](https://www.youtube.com/watch?v=FMEFJiepbZY) — 5분 01초 · 13,086회 · 2026-11-25

#### EN13. Team Rocket Joey (@teamrocketjoey) — [EN13 채널 링크](https://www.youtube.com/channel/UCFaG10hKSZGJknkLZp07hJA)
- **개설** 2020-11-05 · **구독** 19,500 · **영상** 1,282편 · **누적 조회** 4,807,558회
- **최근 30일 업로드** 17편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 9,691회
- **포맷** 얼굴 출연(2인) — 마이크 토크 · 10~15분
- **후킹 포인트** 리셀러 공황·절판 루머 해설
- **대표 영상**:
  1. [Pokemon Resellers Are In FULL BLOWN PANIC](https://www.youtube.com/watch?v=itKQpSLJHF0) — 15분 15초 · 36,729회 · 2026-11-28
  2. [Confirmed: Pokemon 30th Celebration Is Out Of Print](https://www.youtube.com/watch?v=scNmtOI1G8k) — 10분 58초 · 19,709회 · 2026-12-03
  3. [Pokemon Influencers Are In Complete Denial… Brace For Impact](https://www.youtube.com/watch?v=iOrjeAjo0TU) — 9분 44초 · 18,798회 · 2026-11-30

#### EN14. Pokemonsta (@pokemonstatcg) — [EN14 채널 링크](https://www.youtube.com/channel/UCsXk7hCn6jvstQ1QgHLrgBQ)
- **개설** 2018-08-16 · **구독** 7,830 · **영상** 229편 · **누적 조회** 1,121,242회
- **최근 30일 업로드** 2편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 24,872회
- **포맷** 얼굴 출연 — 현장·셀프촬영 · 10~18분
- **후킹 포인트** 하락장에서 카드 팔기 실험
- **대표 영상**:
  1. [I Tried Selling Pokémon Cards in a Crashing Market (It was Brutal)](https://www.youtube.com/watch?v=8_IHAuBVe0s) — 18분 19초 · 43,054회 · 2026-11-26
  2. [Can You Still Make Money Selling Pokémon Cards in a Crash?](https://www.youtube.com/watch?v=7iKujZfUxwQ) — 10분 28초 · 6,691회 · 2026-12-10

#### EN15. Treasure Theory💎 (@treasuretheory) — [EN15 채널 링크](https://www.youtube.com/channel/UCHrFeKO0lgKBU66wOdBDzmg)
- **개설** 2025-02-23 · **구독** 11,600 · **영상** 256편 · **누적 조회** 5,521,286회
- **최근 30일 업로드** 9편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 11,247회
- **포맷** 무얼굴 — 카드 콜라주+텍스트 · 12~16분
- **후킹 포인트** 원피스 TCG 시장 문제점 분석
- **대표 영상**:
  1. [The One Piece TCG Is Facing 3 SERIOUS Problems Right Now](https://www.youtube.com/watch?v=hyqK1Pv9ubY) — 16분 27초 · 47,094회 · 2026-11-27
  2. [3 Reasons EB06 Could SHOCK the Entire One Piece TCG Market](https://www.youtube.com/watch?v=3eFzO9gUPQs) — 12분 08초 · 22,125회 · 2026-12-14
  3. [One Piece TCG Investors Are Taking a HUGE Risk Right Now... (Market Watch Update | Dec.3rd, 2026)](https://www.youtube.com/watch?v=9TWhIrPbxc4) — 16분 23초 · 19,629회 · 2026-12-03

#### EN16. Kaizoku Ice TCG (@kaizokuicetcg) — [EN16 채널 링크](https://www.youtube.com/channel/UCdwSgmcazXtn2pNOaiIpmZw)
- **개설** 2025-02-06 · **구독** 14,100 · **영상** 329편 · **누적 조회** 2,794,354회
- **최근 30일 업로드** 10편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 9,121회
- **포맷** 얼굴 출연 — 진행자+카드 · 13~33분
- **후킹 포인트** 원피스 TCG 신세트·리크·시장
- **대표 영상**:
  1. [I've NEVER Seen a One Piece TCG Collection Like This...](https://www.youtube.com/watch?v=7tMPz28qZZs) — 26분 20초 · 18,298회 · 2026-12-07
  2. [Did Bandai Just Reveal the WORST One Piece TCG Set EVER?! (EB-06 LEAKS)](https://www.youtube.com/watch?v=4paTTaW1i_k) — 13분 12초 · 12,329회 · 2026-12-12
  3. [The One Piece Market Is DEAD... So What Should You ACTUALLY Buy |  One Piece TCG Market Watch](https://www.youtube.com/watch?v=uUyWyAjO7Ds) — 33분 25초 · 11,584회 · 2026-12-09

#### EN17. Skypiea Deals (@skypieadeals) — [EN17 채널 링크](https://www.youtube.com/channel/UCXC-o7Quov6Vg4ri_t2UDPg)
- **개설** 2023-04-04 · **구독** 1,180 · **영상** 47편 · **누적 조회** 379,460회
- **최근 30일 업로드** 22편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 2,672회
- **포맷** 무얼굴 — 카드+가격 변동 텍스트 · 60~74초 쇼츠
- **후킹 포인트** 원피스 카드 일일 시세 쇼츠
- **대표 영상**:
  1. [OP-18's top cards, one week later 📉 Day one vs now #shorts #onepiece #onepiecetcg #onepiececardgame](https://www.youtube.com/watch?v=nJ837wQvLbY) — 1분 14초 · 21,917회 · 2026-11-27
  2. [These One Piece Cards Are Going to the Moon 🚀 #shorts #onepiecetcg #onepiece #onepiececardgame #tcg](https://www.youtube.com/watch?v=cZLnG4aq4sw) — 1분 · 17,029회 · 2026-12-12
  3. [8 More One Piece Cards That Crashed (Buy Them Now?) #shorts #onepiece #onepiecetcg #onepiececardgame](https://www.youtube.com/watch?v=bjNI8-mCbDA) — 1분 07초 · 13,987회 · 2026-12-06

#### EN18. Just For Kicks Collectables (@just_for_kicks_collectables) — [EN18 채널 링크](https://www.youtube.com/channel/UCmPzHgdbN6jRQARd7cjhcSQ)
- **개설** 2025-12-22 · **구독** 61,900 · **영상** 193편 · **누적 조회** 127,596,666회
- **최근 30일 업로드** 15편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 351,217회
- **포맷** 얼굴 출연(스킷) — 풍자 스킷 · 40~60초 쇼츠
- **후킹 포인트** 스캘핑·시장 붕괴 풍자 스킷 쇼츠
- **대표 영상**:
  1. [My Solution To Pokemon Scalping #shorts](https://www.youtube.com/watch?v=2515FUzlvRQ) — 1분 · 964,613회 · 2026-12-14
  2. [Pokémon Market Is Crashing 📉 #shorts](https://www.youtube.com/watch?v=Y70KvbolJ6E) — 41초 · 829,572회 · 2026-11-22
  3. [Massive Pokemon Scalper L #shorts](https://www.youtube.com/watch?v=-iDOLzDcucM) — 42초 · 601,840회 · 2026-12-16

#### EN19. It Was Never A Phase Cards (@itwasneveraphasecards) — [EN19 채널 링크](https://www.youtube.com/channel/UCePvxCHy42gdfsFvNDBRQdQ)
- **개설** 2023-03-16 · **구독** 53,300 · **영상** 1,494편 · **누적 조회** 10,835,174회
- **최근 30일 업로드** 38편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 11,699회
- **포맷** 라이브(얼굴 미확인) — 포켓몬센터 대기열 라이브 · 3~5시간
- **후킹 포인트** 포켓몬센터 대기열·리스톡 속보
- **대표 영상**:
  1. [Pokemon Center Queue LIVE NOW! Flowing Fists!](https://www.youtube.com/watch?v=T3sT3ndcTFA) — 5시간 8분 · 74,154회 · 2026-12-14
  2. [Pokemon Center Queue LIVE!! Old PC ETBs LOADED!! + Costco Queue Live Too!](https://www.youtube.com/watch?v=eIUXm6auREY) — 3시간 0분 · 35,790회 · 2026-12-09
  3. [30th UPC Invite Emails Being Sent NOW!](https://www.youtube.com/watch?v=ptQ31s-WOag) — 27초 · 26,263회 · 2026-12-02

#### EN20. tcgatl (@shoptcgatl) — [EN20 채널 링크](https://www.youtube.com/channel/UCft1Lohxh2fdQPodXzVtVTw)
- **개설** 2025-07-03 · **구독** 780 · **영상** 131편 · **누적 조회** 1,090,310회
- **최근 30일 업로드** 9편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 1,371회
- **포맷** 무얼굴 — 제품 사진+텍스트 · 43~103초 쇼츠
- **후킹 포인트** 월마트·베스트바이 드롭 속보 쇼츠
- **대표 영상**:
  1. [HUGE Walmart Black Friday Pokémon Drop Tomorrow! 🚨 #Pokemon #TCGATL](https://www.youtube.com/watch?v=88WIk96Dmt4) — 1분 06초 · 1,790회 · 2026-11-24
  2. [MASSIVE Best Buy Pokémon Drop This Friday! 🚨 #Pokemon #TCGATL](https://www.youtube.com/watch?v=hoHj14CRUCQ) — 43초 · 1,607회 · 2026-12-01
  3. [$44 MILLION for 10 Pokémon Cards?! 🤯 #Pokemon #TCGATL](https://www.youtube.com/watch?v=G4plfCGHIQ4) — 1분 43초 · 1,603회 · 2026-12-03

#### EN21. Charmander Restocks (@charmanderrestocks) — [EN21 채널 링크](https://www.youtube.com/channel/UCjhBlFJt9JWw5xZ0kidJVzA)
- **개설** 2026-04-26 · **구독** 209 · **영상** 164편 · **누적 조회** 191,542회
- **최근 30일 업로드** 40편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 1,016회
- **포맷** 무얼굴 — 신제품 사진+텍스트 · 23~31초 쇼츠
- **후킹 포인트** 리스톡·신제품 info 쇼츠
- **대표 영상**:
  1. [🚨 NEW Pokémon Heroic Charge Tins REVEALED! Pikachu, Eevee & Mega Rayquaza! 😱🔥](https://www.youtube.com/watch?v=RYoz5fEcW7E) — 26초 · 2,496회 · 2026-12-07
  2. [🚨 Target Is Planning 2 MORE HUGE Pokémon 30th Anniversary Restocks! 😱🔥](https://www.youtube.com/watch?v=WoslKGv8EUk) — 23초 · 1,494회 · 2026-12-05
  3. [🚨 Pokémon Center Just Loaded 14 NEW Holiday Bundles! 30th Anniversary & MORE! 😱🔥](https://www.youtube.com/watch?v=kNGrsr1_qrY) — 31초 · 1,396회 · 2026-12-08

#### EN22. The Geoff Wilson Show (@itsgeoffwilson) — [EN22 채널 링크](https://www.youtube.com/channel/UCKfTwBjV3WXBLSQDWJIgNEQ)
- **개설** 2021-02-22 · **구독** 82,800 · **영상** 594편 · **누적 조회** 42,481,236회
- **최근 30일 업로드** 17편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 4,469회
- **포맷** 얼굴 출연 — 스튜디오 토크 · 35~42분
- **후킹 포인트** 스포츠카드 시장·딜러 붕괴 분석
- **대표 영상**:
  1. [Dealers and Breakers Are Getting ABSOLUTELY CRUSHED Right Now](https://www.youtube.com/watch?v=gUf02UxZKvY) — 42분 27초 · 139,817회 · 2026-12-02
  2. [Card Prices Keep FALLING... Will It Ever Stop?](https://www.youtube.com/watch?v=tvVvvmVddGI) — 39분 04초 · 51,616회 · 2026-12-16
  3. [6 Costly Legal Mistakes Card Collectors Don't Know They're Making](https://www.youtube.com/watch?v=mCiY7SmkbPs) — 37분 29초 · 42,882회 · 2026-11-25

#### EN23. NEO Cards & Comics (@neo_cards_comics) — [EN23 채널 링크](https://www.youtube.com/channel/UCkry0N3iMPzDLUBr24i4fcQ)
- **개설** 2006-06-29 · **구독** 22,900 · **영상** 2,491편 · **누적 조회** 9,311,445회
- **최근 30일 업로드** 28편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 7,895회
- **포맷** 무얼굴 — PSA 이미지+텍스트 · 11~22분
- **후킹 포인트** PSA 정책·그레이딩·시장 뉴스
- **대표 영상**:
  1. [PSA Brings Back Bulk Grading—but Not the Old Prices.](https://www.youtube.com/watch?v=LsZVR2QT2aY) — 13분 · 24,162회 · 2026-12-01
  2. [What's REALLY Going On in the Sports Card Market? I Went to Find Out.](https://www.youtube.com/watch?v=y5K3sxEiZO8) — 21분 45초 · 17,531회 · 2026-12-15
  3. [PSA Grades Your Card. Its New Terms Say It Could Buy It, Too.](https://www.youtube.com/watch?v=XFmjZeq4GC0) — 10분 43초 · 15,576회 · 2026-12-10

#### EN24. The Collector Files (@thecollector-files) — [EN24 채널 링크](https://www.youtube.com/channel/UCVOpkgVbedT6JHEQnEw3umA)
- **개설** 2026-03-12 · **구독** 3,750 · **영상** 642편 · **누적 조회** 1,162,486회
- **최근 30일 업로드** 40편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 212회
- **포맷** 무얼굴 — 매장 진열대 배경+텍스트 · 9~11분
- **후킹 포인트** 스포츠카드 시장 분석·위조 비화
- **대표 영상**:
  1. [Why Collectors Are Skipping the New Stuff](https://www.youtube.com/watch?v=nxGyP5-PWG4) — 9분 01초 · 9,975회 · 2026-12-08
  2. [He Forged Babe Ruth for 20 Years](https://www.youtube.com/watch?v=CJTrcXlNRyQ) — 11분 32초 · 8,184회 · 2026-12-04
  3. [The 1986 Set Almost Nobody Completed](https://www.youtube.com/watch?v=O85pl15SMEc) — 11분 15초 · 3,086회 · 2026-12-11

#### EN25. Market Movers by Sports Card Investor (@marketmovers) — [EN25 채널 링크](https://www.youtube.com/channel/UC3y-tzk-Gob0cIXTCG7SXVg)
- **개설** 2021-02-22 · **구독** 73,600 · **영상** 371편 · **누적 조회** 9,880,692회
- **최근 30일 업로드** 9편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 6,972회
- **포맷** 얼굴 출연 — 매장 현장 리포팅 · 32~58분
- **후킹 포인트** 스포츠카드 시장 데이터·투자
- **대표 영상**:
  1. [I Sold My Best Sports Cards to a Card Shop](https://www.youtube.com/watch?v=soynSsmZ_ho) — 32분 07초 · 55,826회 · 2026-11-23
  2. [The Uncomfortable Truth About the Sports Card Market](https://www.youtube.com/watch?v=fmqo74qz2zE) — 47분 55초 · 53,582회 · 2026-12-14
  3. [How I'd Invest $1,000 to $25,000 in Sports Cards](https://www.youtube.com/watch?v=pfzcNa9qK-8) — 57분 44초 · 23,467회 · 2026-12-07

#### EN26. Pawn Goldmine (@pawngoldmine) — [EN26 채널 링크](https://www.youtube.com/channel/UCbVDbDjyWlsysOm0DVznzqQ)
- **개설** 2026-02-13 · **구독** 135,000 · **영상** 405편 · **누적 조회** 348,795,436회
- **최근 30일 업로드** 40편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 81,947회
- **포맷** 무얼굴(손) — 전당포 현장 클로즈업+텍스트 · 35~45초 쇼츠
- **후킹 포인트** 희귀 굿즈·피규어·레고 감정 비화
- **대표 영상**:
  1. [The Rarest Funko Pop Ever? Seller Asks $1 Million 🎫💰](https://www.youtube.com/watch?v=2zlaWjmssQw) — 40초 · 6,164,425회 · 2026-12-03
  2. [Corey Can't Believe the Price of These LEGO Minifigures 😱💸](https://www.youtube.com/watch?v=2QZnqRXhwv0) — 45초 · 1,315,920회 · 2026-12-13
  3. [Original 1980 Rubik's Cube Still Sealed in the Package 🧩😳](https://www.youtube.com/watch?v=BUHAXDzF19A) — 35초 · 1,176,300회 · 2026-12-11

#### EN27. Zucco (@zuccofigures) — [EN27 채널 링크](https://www.youtube.com/channel/UCmgYEDk3A37BzjULXgSGFpw)
- **개설** 2015-04-22 · **구독** 21,300 · **영상** 201편 · **누적 조회** 2,698,501회
- **최근 30일 업로드** 2편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 31,545회
- **포맷** 얼굴 출연 — 피규어룸 배경 토크 · 20~23분
- **후킹 포인트** 피규어 수집가 담론·컬렉션 관리
- **대표 영상**:
  1. [I've Changed as a Figure Collector and That's Ok.](https://www.youtube.com/watch?v=t6q1bnpYXgA) — 23분 18초 · 44,310회 · 2026-12-02
  2. [I Let My Anime Figure Backlog Get Outta Hand. Let's Fix That.](https://www.youtube.com/watch?v=g8QKDZnLmak) — 20분 01초 · 18,781회 · 2026-12-16

### 🇯🇵 일본 채널 상세

#### JP1. ポケカ最新情報研究所しょう (@user-yuri0083) — [JP1 채널 링크](https://www.youtube.com/channel/UCWOlDtUPOSdtElhWP1C2y8Q)
- **개설** 2023-06-04 · **구독** 16,300 · **영상** 712편 · **누적 조회** 22,389,826회
- **최근 30일 업로드** 21편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 90,352회
- **포맷** 무얼굴 — 카드+충격 타이포 · 1~2분 쇼츠
- **후킹 포인트** 매일 포켓카 최신정보·30주년 뉴스
- **대표 영상**:
  1. [12月14日のポケカ30thの最新情報がとんでもないことに...](https://www.youtube.com/watch?v=C-h2UBhTaV4) — 1분 42초 · 786,080회 · 2026-12-14
  2. [11月30日のポケカの最新情報がとんでもないことに...](https://www.youtube.com/watch?v=X4lB8I13Ysw) — 1분 02초 · 336,442회 · 2026-11-30
  3. [12月5日のポケカの最新情報がとんでもないことに...](https://www.youtube.com/watch?v=82_ImzvcpaE) — 1분 16초 · 187,313회 · 2026-12-05

#### JP2. タイヘイ@サウスTV【遊戯王解説】 (@タイヘイ遊戯王解説) — [JP2 채널 링크](https://www.youtube.com/channel/UCdBU4qCDToP-H_ImP1kqkKg)
- **개설** 2019-02-08 · **구독** 15,500 · **영상** 545편 · **누적 조회** 76,227,130회
- **최근 30일 업로드** 39편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 51,375회
- **포맷** 무얼굴 — 카드+텍스트 · 24~67초 쇼츠
- **후킹 포인트** 유희왕 환경·카드 고가 소식 1분 해설
- **대표 영상**:
  1. [ついにオシリスの天空竜が環境に！？ #遊戯王 #トレカ #yugioh #最新情報 #shorts #vジャンプ #ocg #short #1分遊戯王解説 #オバフレ #武藤遊戯 #vジャンプ](https://www.youtube.com/watch?v=6gJNEHGH3Zg) — 1분 07초 · 364,868회 · 2026-12-07
  2. [今強化されるのがオマエかよｗｗｗ #遊戯王 #トレカ #yugioh #最新情報 #shorts #vジャンプ #ocg #short #1分遊戯王解説 #オバフレ #海馬瀬人 #青眼の白龍](https://www.youtube.com/watch?v=ZCbROWkKVcQ) — 40초 · 282,594회 · 2026-11-22
  3. [遊戯王初期世代の切実な願望ｗｗｗ #遊戯王 #short #トレカ #yugioh #初期 #平成  #shorts #ocg  #考察 #昭和 #平成レトロ #あるある#武藤遊戯 #1分遊戯王解説](https://www.youtube.com/watch?v=OzDwh9WSd-U) — 24초 · 218,018회 · 2026-11-21

#### JP3. Hiro【ポケカ動画投稿】 (@hiro_pokeca) — [JP3 채널 링크](https://www.youtube.com/channel/UCopeRzknvUe0anTrQxkKH8w)
- **개설** 2011-12-19 · **구독** 50,600 · **영상** 1,573편 · **누적 조회** 47,928,060회
- **최근 30일 업로드** 40편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 11,143회
- **포맷** 무얼굴 — 카드 가격 나열 표 · 2.5~10분
- **후킹 포인트** 발매 직후 전종 카드 가격 랭킹
- **대표 영상**:
  1. [【ポケカ】発売から1日後！完全版！『ハドウシーカー』全種価格ランキング！ノーマル,R,RR,AR,SR,SAR,MUR【Pokémon cards】Aura Seeker price ranking](https://www.youtube.com/watch?v=gHtnUzE3bUw) — 10분 08초 · 54,276회 · 2026-11-27
  2. [【ポケカ】ゲンガーSAR高騰！『30th CELEBRATION』最新相場ランキング！【Pokémon cards】30th CELEBRATION Price ranking](https://www.youtube.com/watch?v=nnvGcEzxNu8) — 3분 42초 · 45,658회 · 2026-12-15
  3. [【ポケカ】初動価格ランキング！『ハドウシーカー』【Pokémon cards】Aura Seeker rank](https://www.youtube.com/watch?v=2OGOQqIFZaE) — 2분 41초 · 41,711회 · 2026-11-26

#### JP4. ポケラボ【ポケモンカード】 (@pokelaboo) — [JP4 채널 링크](https://www.youtube.com/channel/UCWXgRhHfBO_asGnsk2w0JFw)
- **개설** 2024-03-25 · **구독** 316 · **영상** 16편 · **누적 조회** 173,751회
- **최근 30일 업로드** 8편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 5,735회
- **포맷** 무얼굴 — 카드 콜라주+텍스트 · 7~8분
- **후킹 포인트** 대폭락 이유·고가 카드 분석
- **대표 영상**:
  1. [【ポケモンカード】30thやあのカードが大暴落!?素体やPSA10が半額以下に...【ポケカ】](https://www.youtube.com/watch?v=gMSgVLDh7Cs) — 7분 35초 · 41,230회 · 2026-11-29
  2. [【ポケモンカード】大暴落の理由は3つ!?素体やPSA10を焦って年末に売り切るのは要注意!!【ポケカ】](https://www.youtube.com/watch?v=3pWGS_SD3WM) — 7분 54초 · 16,971회 · 2026-12-01
  3. [【ポケモンカード】イーブイやピカチュウが大高騰!?大化けしたカードは7倍に!!【ポケカ】](https://www.youtube.com/watch?v=VdoK4OarqFo) — 7분 20초 · 7,924회 · 2026-11-22

#### JP5. ポケカ10秒ランキング【高騰速報】 (@pokeca10sec) — [JP5 채널 링크](https://www.youtube.com/channel/UCHJ6_fEr36SEJvINV8mHsQQ)
- **개설** 2026-11-21 · **구독** 38 · **영상** 30편 · **누적 조회** 275,668회
- **최근 30일 업로드** 30편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 5,274회
- **포맷** 무얼굴 — 랭킹 표+그래프 · 10~13초 쇼츠
- **후킹 포인트** 10초 쇼츠로 매일 상승률 랭킹
- **대표 영상**:
  1. [ハドウシーカー高騰|1週間で最大+30.6%【12/8】 #ポケカ #ポケカ相場](https://www.youtube.com/watch?v=s_Mg1o6RLpo) — 13초 · 47,603회 · 2026-12-08
  2. [30th CELEBRATION相場|1日で3枚売り切れ・9枚が在庫ゼロ【12/13】 #ポケカ #ポケカ相場](https://www.youtube.com/watch?v=FiZOizbPEks) — 11초 · 39,322회 · 2026-12-13
  3. [【新弾】ハドウシーカー 相場ランキング 12月5日(7日前比) #ポケカ #Shorts](https://www.youtube.com/watch?v=Qz00aXEDpJM) — 10초 · 25,320회 · 2026-12-05

#### JP6. ポケカ相場ランキング (@pokeca-ranking) — [JP6 채널 링크](https://www.youtube.com/channel/UCqFRYUPqlOMgoBHK9puKWlQ)
- **개설** 2026-08-26 · **구독** 1,090 · **영상** 155편 · **누적 조회** 1,121,281회
- **최근 30일 업로드** 38편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 2,003회
- **포맷** 무얼굴 — 카드 랭킹 표 · 80초~5분
- **후킹 포인트** 전 카드 판매·매입가 일일 랭킹
- **대표 영상**:
  1. [【ポケカ相場】ミュウ 高額ランキングTOP15｜1位はいくら？](https://www.youtube.com/watch?v=p9Ea-eiUPP0) — 1분 21초 · 23,394회 · 2026-11-24
  2. [【ワンピカード】OP18 神の支配 当たりランキングTOP15｜1位は2位の約5倍！？【ワンピカード相場】](https://www.youtube.com/watch?v=VZf_yQD4uiw) — 1분 28초 · 10,305회 · 2026-11-21
  3. [【ポケカ30周年】ミュウRGBが急落！レッド69.8万円・グリーン/ブルー52.8万円、買取は？｜30th CELEBRATION 販売＆買取価格【ポケカ30周年 相場】](https://www.youtube.com/watch?v=dX0E8AAb7-U) — 5분 29초 · 9,290회 · 2026-11-28

#### JP7. トレチャン　ポケカ再販・抽選・相場速報 (@pokemoncard-f5s) — [JP7 채널 링크](https://www.youtube.com/channel/UCkm0w9KSvtH5ns-EskSPyfQ)
- **개설** 2025-09-27 · **구독** 3,530 · **영상** 82편 · **누적 조회** 358,763회
- **최근 30일 업로드** 40편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 3,632회
- **포맷** 무얼굴 — 상품·편의점 사진+텍스트 · 44초~11분
- **후킹 포인트** 재판매·추첨·시세 속보 (로손/세븐)
- **대표 영상**:
  1. [【ポケカ再販】12/18(金) 30周年パックは夜のローソンでも買えた!?・30周年BOXの抽選は今夜締切7店 #Shorts](https://www.youtube.com/watch?v=Qq4UYd5nV-Y) — 44초 · 13,219회 · 2026-12-18
  2. [【ポケカ再販】12/15(火) 30周年パックが今朝ローソンで買えた！明日の朝もチャンス？セブンは別のパックも・イオンの抽選は今日11時から #Shorts](https://www.youtube.com/watch?v=IkOLfNrlhyo) — 1분 · 12,048회 · 2026-12-15
  3. [【朝のポケカニュース】FUTURISTIC BOX当選発表は今日15時…当たったら買い？見送り？ハドウシーカーBOXは夜に一時、定価以下【12/17】](https://www.youtube.com/watch?v=ZH4lSPcRExs) — 11분 13초 · 9,840회 · 2026-12-16

#### JP8. バナナの趣味チャンネル (@banana877) — [JP8 채널 링크](https://www.youtube.com/channel/UC9a5hHr1RY39qKSeSijOGcQ)
- **개설** 2021-08-03 · **구독** 8,050 · **영상** 145편 · **누적 조회** 2,123,789회
- **최근 30일 업로드** 39편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 10,768회
- **포맷** 무얼굴 — 카드+텍스트 · 3~4분
- **후킹 포인트** 30주년 고가·재판매 추첨 긴급 해설
- **대표 영상**:
  1. [【ポケカ】鬼気迫る状況！！30th一斉に高騰！ただ、間も無く崩壊が始まるかもしれません・・・。【ポケモンカード】](https://www.youtube.com/watch?v=y3zj69B3fYk) — 3분 47초 · 36,095회 · 2026-12-06
  2. [【ポケカ】現状がヤバすぎて怖い！！明日が決戦！？再販、当落発表ラッシュでどうなるポケモンカード！【再販抽選】](https://www.youtube.com/watch?v=y4RdwOqTCP0) — 3분 15초 · 28,176회 · 2026-12-15
  3. [【ポケカ】とんでもない発表が！！今後市場は大荒れ、波乱の展開幕開けか！？【ポケモンカード再販抽選】](https://www.youtube.com/watch?v=bbPcXigS04o) — 3분 56초 · 23,311회 · 2026-12-18

#### JP9. たすくTV / ポケカ相場分析 (@tasuku-tv) — [JP9 채널 링크](https://www.youtube.com/channel/UCaN_CRKaeTh1zgsC3ukzkWg)
- **개설** 2023-05-28 · **구독** 9,110 · **영상** 272편 · **누적 조회** 2,449,469회
- **최근 30일 업로드** 23편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 4,552회
- **포맷** 무얼굴 — 카드+텍스트 · 43초~24분
- **후킹 포인트** 고가 카드 역사·매수 순서 분석
- **대표 영상**:
  1. [【ポケカ 30th】25周年『MレックウザEX』の高騰を忘れるな！ 『レックウザ』の歴史は繰り返す…#ポケモンカード #30周年 #ハドウシーカー #抽選 #予約 #再販 #RGB #FUR #SAR](https://www.youtube.com/watch?v=K1xMpacUowg) — 43초 · 37,537회 · 2026-11-22
  2. [【ポケカ 30th】買う順番を間違えるな！30周年の「神カード」が取り返しがつかなくなる！](https://www.youtube.com/watch?v=TMbT7RpXaCk) — 21분 49초 · 34,653회 · 2026-12-16
  3. [【ポケカ】まさかのセール相場到来！30thもそれ以外も、高騰していた「激ヤバカード」が安すぎて買い！押さえないともったいない！](https://www.youtube.com/watch?v=sZj6VKTlhgg) — 23분 42초 · 31,051회 · 2026-12-09

#### JP10. ショウキ【ポケカコレクション投資】 (@shoukinopokeka) — [JP10 채널 링크](https://www.youtube.com/channel/UCqd-rIO43uX68XpJYM1xCzQ)
- **개설** 2023-01-26 · **구독** 103,000 · **영상** 2,704편 · **누적 조회** 20,522,435회
- **최근 30일 업로드** 30편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 4,196회
- **포맷** 무얼굴 — 카드 가격 대조+텍스트 · 13~17분
- **후킹 포인트** 5년 실록·PSA 시세·투자
- **대표 영상**:
  1. [【ポケモンカード】美品は5,200円→PSA10は85,000円で取引が成立。今だけの価格に踊らされるな！](https://www.youtube.com/watch?v=cbJgjxbBAdM) — 14분 21초 · 12,852회 · 2026-11-26
  2. [【ポケカ投資】価格と取引件数がそろって上昇中！高騰期待のカード20選](https://www.youtube.com/watch?v=3R9tEmeHB1s) — 16분 42초 · 10,205회 · 2026-12-05
  3. [【ポケカ高騰予想】PSA10より4万円安い？僕が“美品”で買った高騰期待カード3選！](https://www.youtube.com/watch?v=5UOziJHxD38) — 13분 16초 · 8,828회 · 2026-11-22

#### JP11. つむぎのフィギュア紹介ch (@つむぎのフィギュア紹介ch) — [JP11 채널 링크](https://www.youtube.com/channel/UC7m_0WpCmafwB2brVGG9bmw)
- **개설** 2025-03-08 · **구독** 10,800 · **영상** 1,762편 · **누적 조회** 15,236,235회
- **최근 30일 업로드** 40편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 3,684회
- **포맷** 무얼굴 — 경품 사진+아바타 일러스트 · 27~39초 쇼츠
- **후킹 포인트** 이치방쿠지 첫날 시세 30초 쇼츠
- **대표 영상**:
  1. [【初日相場】 アベンジャーズ  ドゥームズデイ ハッピーくじ MARVEL フィギュア Avengers 一番くじ](https://www.youtube.com/watch?v=IARtOyB8gCc) — 27초 · 26,516회 · 2026-12-18
  2. [【初日相場】一番くじ ミセス Mrs  GREEN APPLE ～SCENT OF WINTER～  MGA 相場 ミセス・グリーン・アップル](https://www.youtube.com/watch?v=PN18HcEcfic) — 37초 · 23,005회 · 2026-12-19
  3. [【初日相場】一番くじ 五等分の花嫁＊ 〜beachside memories〜 ごとよめ 相場 フィギュア 相場](https://www.youtube.com/watch?v=Epo00W0d_Y4) — 39초 · 19,695회 · 2026-12-16

#### JP12. くじっクス (@kuji_dachs) — [JP12 채널 링크](https://www.youtube.com/channel/UC_vvtJjJxSuMeQOe4jcIuoA)
- **개설** 2026-04-23 · **구독** 290 · **영상** 90편 · **누적 조회** 184,979회
- **최근 30일 업로드** 40편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 1,418회
- **포맷** 무얼굴 — 경품 라인업+텍스트 · 90초~14분
- **후킹 포인트** 이치방쿠지 상품별 시세 데이터 랭킹
- **대표 영상**:
  1. [【全ラインナップ】一番くじ ホロライブ ～Fairy tale Style～ 4人のフィギュアとボイスクロック #shorts](https://www.youtube.com/watch?v=4EHJNkoUnDI) — 1분 31초 · 12,389회 · 2026-12-18
  2. [【一番くじ ドラゴンボール】全相場ランキングTOP30｜神龍を全部そろえたらいくら？【2026年12月】](https://www.youtube.com/watch?v=IER_IjMx9aw) — 13분 18초 · 5,716회 · 2026-12-10
  3. [【一番くじ 進撃の巨人】結局、巨人の買い時はいつだった？](https://www.youtube.com/watch?v=mznV53BFyZo) — 13분 53초 · 4,894회 · 2026-12-06

#### JP13. こんちきちゃんねる (@konchiki_channel) — [JP13 채널 링크](https://www.youtube.com/channel/UCEHIwr-FpK9uU8Ml_XkQabw)
- **개설** 2023-04-20 · **구독** 4,790 · **영상** 5,987편 · **누적 조회** 6,203,111회
- **최근 30일 업로드** 40편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 507회
- **포맷** 무얼굴 — 경품 사진+그래프 · 55~108초
- **후킹 포인트** 이치방쿠지 날짜별 시세 그래프 해설
- **대표 영상**:
  1. [【一番くじ 5日目相場】A賞･B賞[2体セット]が急上昇！大きく価格を上げた相場をチェック！『一番くじ 金色のガッシュ！！』【グラフで解説】](https://www.youtube.com/watch?v=Y2KrvlHkFQo) — 1분 48초 · 2,999회 · 2026-12-16
  2. [【Happyくじ 相場情報】初日『Happyくじ / MARVEL『アベンジャーズ / ドゥームズデイ』』Last賞 スティーブ・ロジャース&ソー の初日相場が判明！発売初日の価格をチェック！](https://www.youtube.com/watch?v=G_8yupXflAI) — 55초 · 2,473회 · 2026-12-18
  3. [【一番くじ 20日目相場】ラストワン賞 孫悟空＆ブルマがさらに下落！14日目から20日目にかけて大きく下げた相場推移！『一番くじ ドラゴンボール Fantastic Adventure 3』](https://www.youtube.com/watch?v=YmV4og-QCiQ) — 1분 12초 · 2,147회 · 2026-12-17

#### JP14. トレギャラ: ポケカ相場を、まるごと (@toregyara) — [JP14 채널 링크](https://www.youtube.com/channel/UCgaNMRsFTo-eA8Qb_2Ysnig)
- **개설** 2026-10-20 · **구독** 40 · **영상** 90편 · **누적 조회** 69,582회
- **최근 30일 업로드** 32편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 740회
- **포맷** 무얼굴 — 랭킹 카드+그래프 · 31~33초 쇼츠
- **후킹 포인트** 매일 상승·하락 카드 30초 쇼츠
- **대표 영상**:
  1. [昨日一日で最も値上がりしたカードは？｜ポケカ相場 12月1日](https://www.youtube.com/watch?v=P2ZvyDizj60) — 33초 · 1,164회 · 2026-12-01
  2. [昨日の値上がりランキング 5位→1位｜ポケカ相場 12月3日](https://www.youtube.com/watch?v=q56FK9cxLTY) — 31초 · 1,089회 · 2026-12-03
  3. [昨日一日で最も値上がりしたカードは？｜ポケカ相場 11月30日](https://www.youtube.com/watch?v=QVZjcNZiciQ) — 32초 · 1,076회 · 2026-11-30

#### JP15. 【相場のその先へ】ポケカ相場研究室 (@ポケカ相場研究室-p7b) — [JP15 채널 링크](https://www.youtube.com/channel/UCxw6reQCDBwE3mLH9qnuJ3w)
- **개설** 2026-05-09 · **구독** 387 · **영상** 420편 · **누적 조회** 357,832회
- **최근 30일 업로드** 40편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 588회
- **포맷** 무얼굴 — 다크 데이터 차트 · 91초 쇼츠
- **후킹 포인트** PSA 실거래·상승액 TOP30 데이터 분석
- **대표 영상**:
  1. [【PSA10実売】レックウザGX +28,010円（SSR）｜値上がり金額TOP30 #Shorts 2026/11/28](https://www.youtube.com/watch?v=pVg8pKHJgiI) — 1분 31초 · 2,300회 · 2026-11-27
  2. [【ポケカ相場】ミュウ（B/RGB）が前回比+40,000円｜値上がり金額ランキングTOP23 #Shorts｜2026/12/05](https://www.youtube.com/watch?v=WZDclktIUp8) — 1분 31초 · 1,005회 · 2026-12-05
  3. [【ポケカ相場】ミュウ（B/RGB）が前回比−98,000円｜値下がり金額ランキングTOP20 #Shorts｜2026/12/04](https://www.youtube.com/watch?v=Ki17qUhY_A0) — 1분 31초 · 974회 · 2026-12-04

#### JP16. ひかくハッピー (@hikakuhappy) — [JP16 채널 링크](https://www.youtube.com/channel/UCh_jbRwchGOaBX8NwBdHXnA)
- **개설** 2024-06-14 · **구독** 3,800 · **영상** 5,035편 · **누적 조회** 10,386,539회
- **최근 30일 업로드** 40편 (표본 40편 기준) · 최근 30일 영상 중앙 조회 961회
- **포맷** 무얼굴 — 카드 콜라주+가격표 · 91초 쇼츠
- **후킹 포인트** 발매일 가격 시세 TOP30
- **대표 영상**:
  1. [【初動】MVB1【発売日 価格相場TOP30】ザ・ダーク・サイド・オブ・ディメンジョンズ【2026.12.19】遊戯王 デュエル カード 新弾](https://www.youtube.com/watch?v=BNMcbUSgL-Q) — 1분 31초 · 4,562회 · 2026-12-19
  2. [【初動】hBP10【グローリー・エコー】発売日7時の価格相場TOP30 (2027.12.18発売) ホロライブ カード 新弾](https://www.youtube.com/watch?v=06c1vhQNOFE) — 1분 31초 · 3,743회 · 2026-12-17
  3. [①/3 (M6a)【発売3ヶ月後 価格相場TOP48】30周年セレブレーション【2026.12.16←12.2】ハドウシーカー 30th ポケモン カード ポケカ 新弾](https://www.youtube.com/watch?v=qvkOeAwZfw8) — 24초 · 3,132회 · 2026-12-16

## 5. 추가 후보 · 제외 채널

**추가 후보 (표에는 빠졌지만 참고할 만한 곳)**

| 구분 | 채널 | 개설일 | 구독 | 영상 | 누적 조회 | 특징 |
|---|---|---|---|---|---|---|
| 🇰🇷 | [얭튜브](https://www.youtube.com/channel/UCaIs74lvPtR55skrgg-SRjQ) | 2021-08-18 | 101 | 86 | 130,429 | 포켓몬·스포츠카드 시세 쇼츠만. 최근 30일 40편 전부 정보형(시세) |
| 🇰🇷 | [훈토이TV](https://www.youtube.com/channel/UC3ihyjIvubiIAieg8SlmtIQ) | 2015-07-24 | 200,000 | 1,479 | 107,168,896 | PSA 그레이딩 결과 리뷰 (얼굴 출연 추정). 12월 PSA 40장 결과 3,884회 |
| 🇰🇷 | [핫컬렉](https://www.youtube.com/channel/UChNn1BCGIDEajP8edTasyew) | 2019-04-26 | 7,450 | 419 | 4,043,508 | 스포츠카드·야구카드·KBO 싸인카드·CCG 그레이딩 리뷰 |
| 🇰🇷 | [카드사는 아저씨](https://www.youtube.com/channel/UC2ssJkacozY2OrWScZ06SwA) | 2021-05-06 | 1,270 | 257 | 882,087 | 시세 TOP 10 쇼츠 (조회수는 낮은 편) |
| 🇰🇷 | [연박사](https://www.youtube.com/channel/UC0QDroTajD4HMilIqGziT9A) | 2019-12-14 | 105,000 | 571 | 49,457,482 | 치이카와파크·포케파칸토·산리오 럭키백 등 굿즈 행사 롱폼 리뷰 |
| 🇰🇷 | [TCG 카드 정보 쏙쏙](https://www.youtube.com/channel/UCzi38D2SZKCjJrHrFIO5WvQ) | 2026-04-05 | 69 | 6 | 42,219 | eBay 실거래 기반 주간 TOP 10 롱폼. 2026-04 이후 활동 없음 |
| 🇰🇷 | [앤세이](https://www.youtube.com/channel/UCm060BvZJFhPFOZu9XLIEPA) | 2024-04-22 | 29 | 7 | 38,945 | 유희왕 가격 순위 TOP 7. 2024년 활동 후 휴면 |
| 🇰🇷 | [실버문 유튜브](https://www.youtube.com/channel/UCdf4zJijY0QmVjlB6kKr5Vg) | 2014-08-17 | 77 | 21 | 4,817 | MTG 카드 가격·역사 해설. 2021년 이후 휴면 |
| 🌍 | [Sportscardinvest](https://www.youtube.com/channel/UC40C7esaac-B3b4fhuafgQQ) | 2016-03-08 | 50,900 | 674 | 2,211,739 | 스포츠카드 투자: "5 Sports Cards TANKING Right Now!" |
| 🌍 | [Cardboard Profit](https://www.youtube.com/channel/UCW51sTXpEGLf8rMEUa_YMTA) | 2023-02-19 | 14,800 | 85 | 1,394,399 | 스포츠카드 PSA 그레이딩·수익화 실전 |
| 🌍 | [Hobby Nonsense](https://www.youtube.com/channel/UCRx0hoTHIvvsOdRcYnzofPA) | 2025-01-07 | 3,070 | 811 | 2,471,678 | Target $250 vs $179 박스 가격 논란 등 유통 뉴스 |
| 🌍 | [Polar Chefs](https://www.youtube.com/channel/UCTHdCUW316HIhMLODeq4Spw) | 2021-07-11 | 5,120 | 241 | 1,093,689 | 코스코 30주년 재고·봇팅(리셀러 자동구매) 실태 |
| 🌍 | [Alex](https://www.youtube.com/channel/UCLbEXt_E2B9yAsYoafVdCTA) | 2012-11-20 | 3,150 | 449 | 978,118 | 팝마트 럭키백·스컬판다·히로노 롱폼 리뷰 |
| 🇯🇵 | [ウーピー【トレカ相場】](https://www.youtube.com/channel/UC89k4QlBlysDfqoaUvymtGw) | 2025-06-23 | 1,510 | 166 | 513,282 | 주간 원피스 시장·PSA 벌크 뉴스 롱폼 |
| 🇯🇵 | [絶版ポケカ情報ch🚀](https://www.youtube.com/channel/UCyykvdscBJslF9KGb5b1tLg) | 2023-04-19 | 4,320 | 390 | 1,491,850 | 절판 포켓카 데이터 분석(카드다스·구판) |
| 🇯🇵 | [ちびピカ【ポケカ高騰予想・海外相場】](https://www.youtube.com/channel/UCnZ8A0f5ptcfUurjJhvdHcA) | 2023-10-25 | 5,790 | 113 | 603,462 | 영어판·해외 시세 선행 분석 |
| 🇯🇵 | [やぎ丸【元印刷工がトレカを解説】](https://www.youtube.com/channel/UCAilwkyweLD0JtQ8UllaUBQ) | 2021-08-19 | 11,100 | 153 | 3,634,332 | 전직 인쇄공의 가품·에러카드 감별 (2024년 이후 휴면, 25.5만·15.5만 회) |
| 🇯🇵 | [ポケカ投資のリアル](https://www.youtube.com/channel/UCxVZCZ_-Pt3jvbIxqVBZ7MQ) | 2020-02-02 | 1,380 | 40 | 195,930 | 30주년 시장 전망·PSA/오리파/카드숍 미래 토론 |

**제외한 채널 유형 (참고)**
- 대리깡·라이브·언박싱 중심: `뽀뇸 - 포켓몬`(깡 쇼츠), `달제소`(카드깡 롱폼), `꾹TV`(1.87M·개봉), `랭킹형`(고대박스 개봉), `포켓몬 카드 유튜브 민형`, `해피써킷JTV`, `광앤스톰TCG` 등.
- 캐릭터 굿즈 언박싱·DIY·클립 위주: `폴디FOLDEE`(종이 DIY), `눌구리`(언박싱 브이로그), `숏카츠`(애니 클립), `원댕 탐험대`(가챠 브이로그), `MZ취미`(신상 피규어 짧은 클립).
- 영어권 gacha 게임·키즈 클립(`Gacha Army`, `Chiikawa Park` 등)과 일반 엔터테인먼트 계정은 카드·굿즈 정보 콘텐츠가 아니어서 제외.

## 6. 수집 방법 메모 (재현용)
- API: `config/youtube_api_keys.json`의 YouTube Data API v3 (검색 100유닛/회, 채널·영상·재생목록 조회 1유닛/회). 키 값은 문서에 적지 않음.
- 검색 질의 109개: 국내 61개(포켓몬카드 시세·비싼 카드·폭락·발매일·가품 구별·재테크, 원피스·유희왕·MTG·스포츠카드, 라부부·치이카와·이치방쿠지·팝마트·가챠·굿즈·피규어·서울카드쇼 등), 영어 32개, 일본어 16개.
- 후보 2,092곳 중 최근 업로드 40편의 제목·길이·조회수·발행일을 받아 카드·굿즈 관련 키워드 비중(토픽)과 정보성 키워드 비중(정보), 개봉·라이브 키워드 비중(제외)으로 점수화 → 상위 후보를 채널 설명·최근 영상으로 수동 검수 → 67곳 확정.
- 원본 데이터: `work/tcg_info_bench/discovery.json`(검색 결과), `channels_meta.json`, `uploads.json`, `videos.json`, `final_data.json`, `scored2.json`, 썸네일 `thumbs/`·`sheets/`.
