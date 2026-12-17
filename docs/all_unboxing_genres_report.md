# 전 장르 대리깡·랜덤박스 상세 백서 + 채널 대량 수집

> 저장소 반영본 — 이 문서는 `심화꼬북` 🎁 대리깡·랜덤박스 탭이 쓰는 데이터의 전 장르 백서다. 화면 데이터는 `data/unboxing_channels.json`(국내 183개), 원본 315개 채널 JSON은 조사 작업 폴더에 있다.


> 조사·실측 시점: 2026-12-17 (KST) · YouTube Data API v3 실측 + 웹 원문 교차 확인
> 데이터 파일: `downloads/all_unboxing_channels.json` (채널 315개, 정규화 JSON)

총 **장르 14개**, 채널 **315개** — 국내 183 · 일본 57 · 기타 해외 75(국가 미표기 23개 포함) · 라이브 방송 실측 확인 **179개**.
이전 보고서의 75개 채널은 전부 유지·재검증했고(중복 0건), 그 위에 신규 240개를 더했다.
실측 시점 현재 라이브 방송 중이던 채널 **44개** — TCG 오리파(온리팩스·TCG-LIVE·포케깡 등)와 아트토이·뽑기방이 대부분이었다.


## 1. 수집·검증 방법 (숫자로 남긴 것)

| 단계 | 실행 | 결과 |
|---|---|---|
| 검색 | `search.list` 93회(국내 67 · 일본 10 · 영어권 16) · 90~180일 창 · 최신순/조회수순 교차 | 고유 영상 2,551건 → 고유 채널 후보 **2,300개** |
| 채널 실측 | `channels.list` (구독자·영상수·국가·설명란·핸들) | 2,300개 전부 |
| 업로드 피드 | `playlistItems` (채널별 최근 12개) | 1,211개 채널 |
| 라이브 판정 | `videos.list(liveStreamingDetails)` — actualStartTime·scheduledStartTime·liveBroadcastContent | 영상 14,239건 |
| 장르 배정 | 실제로 등장한 검색 질의의 장르 + 채널명·설명·제목 키워드 투표 | 14개 장르 |

**채택 기준**: 최근 6개월 내 라이브 또는 업로드가 확인되고, 최근 12개 영상 중 40% 이상이 대리깡·브레이크·언박싱·뽑기 계열 제목인 채널. 이전 75개는 활동이 확인되면 유지.
**제외 기준**: 레플리카·짝퉁·이미테이션 판매 채널, 사설 도박·바이백 홍보 채널, 게임 플레이·리뷰·ASMR/D.I.Y 등 판매·개봉과 무관한 채널, 6개월 이상 중단 채널.
**한도 관리**: `config/youtube_api_keys.json`의 2개 키를 공유하므로 이번 조사는 자체 상한(11,500유닛)을 두고 썼고, 2시간 크롤러·저녁 보고용 몫은 건드리지 않았다.


## 2. 장르 총괄표

| 장르 | 채널 | 국내 | 일본 | 기타 | 라이브 확인 | 판매·대행형 | 구독자 중위 | 최다 구독 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| TCG-포켓몬 | 55 | 35 | 16 | 4 | 37 | 27 | 901 | 3,310,000 |
| TCG-원피스 | 11 | 4 | 7 | 0 | 5 | 3 | 7,720 | 75,500 |
| TCG-기타 | 36 | 12 | 16 | 8 | 17 | 7 | 1,190 | 483,000 |
| 스포츠카드 | 40 | 8 | 1 | 31 | 33 | 5 | 7,315 | 169,000 |
| 아트토이 | 53 | 50 | 1 | 2 | 41 | 25 | 1,290 | 35,600 |
| 이치방쿠지 | 31 | 18 | 13 | 0 | 14 | 6 | 4,180 | 129,000 |
| K-POP | 10 | 6 | 2 | 2 | 1 | 2 | 10,910 | 52,900 |
| 애니굿즈 | 28 | 28 | 0 | 0 | 8 | 12 | 240 | 301,000 |
| 레고프라모델 | 3 | 1 | 0 | 2 | 0 | 0 | 105,000 | 232,000 |
| 스쿱자연물 | 21 | 6 | 1 | 14 | 6 | 8 | 845 | 1,890,000 |
| 뷰티문구 | 7 | 3 | 0 | 4 | 1 | 4 | 1,480 | 42,800 |
| 레트로미스터리 | 8 | 0 | 0 | 8 | 7 | 2 | 38,250 | 257,000 |
| 이색뽑기 | 11 | 11 | 0 | 0 | 9 | 6 | 231 | 2,690 |
| 패션럭키백 | 1 | 1 | 0 | 0 | 0 | 1 | 1,040 | 1,040 |
| **합계** | **315** | **183** | **57** | **75** | **179** | **108** | — | — |

읽는 법 — **판매·대행형**은 채널 설명·제목에 주문/구매/입고/구좌/카톡 등 판매 신호가 2개 이상 있는 채널, 나머지는 개봉·콘텐츠형이다. **라이브 확인**은 최근 업로드 12개 안에서 실제 라이브 방송(actualStartTime)이 확인된 채널 수다.


## 3.1 ① TCG — 포켓몬 카드

**채널 55개** · 국내 35 · 일본 16 · 기타 4 · 라이브 확인 37 · 구독자 중위 901


**① 방식** — ㉮ 번호 대리깡(오리파): 1~300구를 미리 팔고 방송에서 순서대로 개봉, 당첨 라인업 보드·구매자 목록·잔여 카운트를 화면에 띄운다. ㉯ 박스깡: 부스터박스 1~수십 박스를 구좌로 쪼개 판매. ㉰ 등급카드(PSA10) 오리파: 1구 단가를 3만~5만원대로 올리고 등급카드를 최상위 상품에 배치. ㉱ 팩 오리파: 낱팩 100~200구를 저단가로 판매. ㉲ 이벤트형: 망가·갓팩·현상금·구좌 2배 등 판매 촉진 장치.
**② 단가·수익구조** — 방송 제목에 그대로 적힌 1구 단가를 모으면 `1,500원`(금손메타몽TCG·모두의TCG, 북미 낱팩) · `5,000원`(피쿠샵LIVE) · `23,000원`(모두의TCG 북미팩) · `30,000~32,900원`(MANPYBREAK-TCG PSA10 200구) · `35,000원`(포케팩라이브 200구) · `구당 50,000원`(리뚜TCG 200구)으로 벌어진다. 1구 35,000원×200구처럼 총액이 수백만 원대가 되고, 수익은 `구좌 판매총액 − 카드 매입원가/시세 − 배송·수수료`로 남는다. 공식 팩 원가는 2026년 6월 인상 후 1팩 1,500원·1박스(30팩) 45,000원, 하이클래스팩 1팩 5,000원(10팩 50,000원)이다. PSA 등급 대행을 붙이는 채널(몽 TCG 등)도 있다.
**③ 타깃** — 20~30대 남성 수집가·투자자. 고가 카드 시세를 실시간으로 비교하는 층이라 "환원율"과 "잔여 힛"에 민감하다.
**④ 주의** — ⑴ 카드를 현금으로 되사는 **바이백은 형법상 도박장 개설죄**로 직행한다(2026-11 국내 보도에서 대형 카드숍 5곳 중 2곳이 바이백 확인). ⑵ 꽝 없는 구조여도 투입액 대비 상품가치 편차가 크면 사행성 논란이 붙는다(국내 법조계 의견 분열, 2026-11 보도). ⑶ 확률·환원율·시세 기준일을 표시하지 않으면 표시광고법·전자상거래법 위반 소지(공정위는 랜덤박스 개별상품 정보 미제공으로 포켓몬코리아에 과태료 100만원을 부과한 사례가 있다). ⑷ 등급카드 위조·재인쇄, 미개봉 박스 재포장 유통에 주의.


| 채널 | 핸들 / 채널ID | 국가 | 구독자 | 유형 | 세부 품목 | 최근 라이브 | 최근 활동 | 판매링크 |
|---|---|---|---:|---|---|---|---|---|
| [PokeRev](https://www.youtube.com/channel/UCUHYM7gs-GZpRGEsskTEqzQ) | ID UCUHYM7g | US | 3,310,000 | 언박싱·개봉 | 포켓몬 | 2026-12-06 | 2026-12-06 | - |
| [DOPA!オリパ](https://www.youtube.com/channel/UCSS24yfhxgpdhcwUWXYnd5A) | ID UCSS24yf | JP | 847,000 | 오리파 | 포켓몬 | - | 2026-12-17 | - |
| [Wenzel TCG](https://www.youtube.com/channel/UCXwr2GuXJNzt_AfnmpQ64sw) | ID UCXwr2Gu | US | 458,000 | 언박싱·개봉 | 포켓몬 | 2026-12-17 | 2026-12-17 | https://www.ebay.com/str/wenzelspokemon |
| [Clovr Cards](https://www.youtube.com/channel/UCEBIbS_nQqmPR4rMb76PdvA) | ID UCEBIbS_ | US | 357,000 | 언박싱·개봉 | 미식축구 | - | 2026-12-16 | - |
| [Pokedge](https://www.youtube.com/channel/UCT-LdDkGfEphlsGVamgXc5w) | ID UCT-LdDk | US | 257,000 | 언박싱·개봉 | 포켓몬 | - | 2026-12-17 | - |
| [サクサク](https://www.youtube.com/channel/UCj9vr3UPNlF3BJzNOf98Qow) | ID UCj9vr3U | JP | 147,000 | 오리파 | 포켓몬, 이치방쿠지 | - | 2026-12-15 | - |
| [キョダイマックスディアルガ](https://www.youtube.com/channel/UCUrO4-U0Z6viUB-b5EOTSyw) | ID UCUrO4-U | JP | 115,000 | 오리파 | 포켓몬, 원피스 | - | 2026-12-16 | - |
| [ぶらくろちゃんねる](https://www.youtube.com/channel/UCv3c5jfWaHXVrDlvPdqjTlQ) | ID UCv3c5jf | JP | 67,400 | 오리파 | 포켓몬 | - | 2026-12-16 | https://burakuro.booth.pm/ |
| [猫の手も借りたい僕](https://www.youtube.com/channel/UCyI-tKIZjeplSHD2DVGcoIg) | ID UCyI-tKI | JP | 49,900 | 오리파 | 포켓몬 | - | 2026-12-17 | - |
| [LiveJackGames /ライブジャックゲームズ](https://www.youtube.com/channel/UCThrUBl7331ObFiU6fktnTA) | ID UCThrUBl | JP | 16,600 | 오리파 | 포켓몬 | 2026-12-17 | 2026-12-17 | https://www.tiktok.com/@jackgames12 |
| [オバチャンチャンネル](https://www.youtube.com/channel/UCiPAYRxM0SXBnoX3Acs-_vQ) | ID UCiPAYRx | JP | 15,700 | 오리파 | 포켓몬 | - | 2026-12-14 | - |
| [오리파매니아](https://www.youtube.com/channel/UCEo9TRJrEWPvG7jOZa2fffw) | ID UCEo9TRJ | JP | 6,040 | 오리파 | 포켓몬 | - | 2026-12-17 | - |
| [사네](https://www.youtube.com/channel/UCifLxvgfdqIdcOTL0EBuXYg) | ID UCifLxvg | KR | 5,540 | 브레이크 | 포켓몬, 바이스슈발츠, 치이카와·먼작귀 | - | 2026-12-13 | - |
| [카드매니아 TCG](https://www.youtube.com/channel/UCQjd4ATi4RiFI1riX_XjYPA) | ID UCQjd4AT | KR | 4,540 | 오리파 | 포켓몬, 원피스 | 2026-12-15 | 2026-12-15 | - |
| [体格ちびゴリラchannel](https://www.youtube.com/channel/UCi3LCbCn6xLn4vlaen4yfEQ) | ID UCi3LCbC | JP | 3,890 | 오리파 | 포켓몬 | 2026-08-30 | 2026-12-17 | - |
| [포케캐치 TCG](https://www.youtube.com/channel/UCVTrEQCam2rll2cDW8UjnAA) | ID UCVTrEQC | KR | 3,130 | 오리파 | 포켓몬, 원피스 | 2026-12-17 | 2026-12-17 | - |
| [GOD-TCG](https://www.youtube.com/channel/UCrpzMTXohZw2lDnWS_Mypfw) | ID UCrpzMTX | KR | 2,270 | 오리파 | 포켓몬, 원피스 | 2026-12-17 | 2026-12-17 | - |
| [Pokeca_dayo 푸키먼](https://www.youtube.com/channel/UC5sXUHBSdPTODlhjIJQBH9w) | ID UC5sXUHB | KR | 1,930 | 오리파 | 포켓몬, 원피스 | - | 2026-12-10 | - |
| [망고 TCG](https://www.youtube.com/channel/UCHvBLO_2IuJLEjVHXyEIlSQ) | ID UCHvBLO_ | KR | 1,710 | 언박싱·개봉 | 포켓몬, 원피스 | 2026-12-17 | 2026-12-17 | - |
| [오광](https://www.youtube.com/channel/UCJkKAmsac2-MOUSklpW2Lhw) | ID UCJkKAms | KR | 1,670 | 오리파 | 포켓몬, 원피스 | 2026-12-17 | 2026-12-17 | - |
| [POKEHIT](https://www.youtube.com/channel/UCpGNgGcVU4vyfvFrhObfCDQ) | ID UCpGNgGc | KR | 1,660 | 오리파 | 포켓몬, 원피스, 드래곤볼 | 2026-12-17 | 2026-12-17 | https://포케히트.com입력! |
| [テンテンちゃんネル](https://www.youtube.com/channel/UCsocVqfy0tmDhRwP0UGQSnA) | ID UCsocVqf | JP | 1,170 | 오리파 | 포켓몬, 유희왕 | - | 2026-12-17 | https://twitter.com/tenten0501ch |
| [카드까는동생](https://www.youtube.com/channel/UCrNsNTHaZEC96YHq655yS4w) | ID UCrNsNTH | KR | 1,100 | 언박싱·개봉 | 포켓몬, 원피스, 드래곤볼 | 2026-12-17 | 2026-12-17 | - |
| [티씨지츄](https://www.youtube.com/channel/UCbI8-334p10i-IUhvrorQ4Q) | ID UCbI8-33 | KR | 1,080 | 오리파 | 포켓몬, 원피스, 바이스슈발츠, 드래곤볼 | 2026-12-16 | 2026-12-16 | - |
| [KADO TCG LIVE](https://www.youtube.com/channel/UC4MXQe1wliGzcrzF4hm3WTA) | ID UC4MXQe1 | KR | 1,050 | 브레이크 | 포켓몬, 원피스 | 2026-12-17 | 2026-12-17 | - |
| [POKEPOP 포케팝](https://www.youtube.com/channel/UCvrCmmr6CuyRG9FgP8Z4-Eg) | ID UCvrCmmr | KR | 953 | 오리파 | 포켓몬, 원피스 | 2026-12-17 | 2026-12-17 | https://riveltcg.com/ |
| [포케팩라이브(Pokepacklive)](https://www.youtube.com/channel/UCWPTy84vKESngpGKbASCUCg) | ID UCWPTy84 | KR | 944 | 오리파 | 포켓몬, 원피스 | 2026-12-17 | 2026-12-17 | - |
| [ポケカストレージチャンネル【毎日ショート更新中】](https://www.youtube.com/channel/UC5A9XuRkxuVOo2QrUbP-MwA) | ID UC5A9XuR | JP | 901 | 오리파 | 포켓몬 | - | 2026-12-17 | - |
| [OOT Moosik](https://www.youtube.com/channel/UCb_AKCCEnJ5Wtdc-56QQ6mg) | ID UCb_AKCC | KR | 884 | 언박싱·개봉 | 포켓몬, 원피스 | 2026-09-06 | 2026-09-06 | - |
| [금손메타몽 TCG](https://www.youtube.com/channel/UCUAbLf4WTxtsDHRR3h-Pd3g) | ID UCUAbLf4 | KR | 777 | 오리파 | 포켓몬, 원피스 | 2026-12-15 | 2026-12-15 | - |
| [はちくま](https://www.youtube.com/channel/UC6B7AaVe1_3_ffb8eoHZNqw) | ID UC6B7AaV | JP | 766 | 오리파 | 포켓몬 | 2026-12-17 | 2026-12-17 | - |
| [힛박스 TCG](https://www.youtube.com/channel/UC1i-KMSe0Rs-6E5Lgxct-6Q) | ID UC1i-KMS | KR | 753 | 브레이크 | 포켓몬, 원피스 | 2026-12-17 | 2026-12-17 | - |
| [온리팩스 TCG](https://www.youtube.com/channel/UCn0ZbIqj_V9b90oC3SVaE1Q) | ID UCn0ZbIq | KR | 698 | 오리파 | 포켓몬, 원피스 | 2026-12-17 | 2026-12-17 | - |
| [몽 TCG](https://www.youtube.com/channel/UCgUnk0ZSX-DfYChtedW9T9g) | ID UCgUnk0Z | KR | 666 | 언박싱·개봉 | 포켓몬, 원피스 | 2026-12-17 | 2026-12-17 | https://monkeypack.co.kr/, https://open.kakao.com/o/g7VOEBCi |
| [MANPYBREAK-TCG](https://www.youtube.com/channel/UCSXwVY2eOcgHgVNDtI03qaQ) | ID UCSXwVY2 | KR | 639 | 오리파 | 포켓몬, 원피스 | 2026-12-16 | 2026-12-16 | - |
| [LUCKY-TCG](https://www.youtube.com/channel/UCEYhH7SfcYrA069PN_YIu1w) | ID UCEYhH7S | KR | 629 | 오리파 | 포켓몬, 원피스, 산리오 | 2026-12-15 | 2026-12-15 | - |
| [WEHIT 위히트 TCG](https://www.youtube.com/channel/UCy9eao0eOKGYw2zj2ewS2nA) | ID UCy9eao0 | KR | 602 | 브레이크 | 포켓몬, 원피스 | 2026-12-16 | 2026-12-16 | - |
| [힛뱅크마켓](https://www.youtube.com/channel/UCoRV-IyFacmXaaSdNP3r6cw) | ID UCoRV-Iy | KR | 547 | 오리파 | 포켓몬, 원피스 | 2026-12-16 | 2026-12-16 | 카톡·오픈톡 |
| [포케팩토리](https://www.youtube.com/channel/UCpQXw3CrJFxw6wS7U4sno3Q) | ID UCpQXw3C | KR | 546 | 오리파 | 포켓몬 | 2026-12-17 | 2026-12-17 | - |
| [해적왕 TCG](https://www.youtube.com/channel/UC_NQsEha8limMm6r3q-SU_A) | ID UC_NQsEh | KR | 492 | 언박싱·개봉 | 포켓몬, 원피스 | 2026-12-16 | 2026-12-16 | - |
| [슬로우 포케카](https://www.youtube.com/channel/UCOlBrRfS3i5Dp5Oe-GFY2Rg) | ID UCOlBrRf | JP | 345 | 오리파 | 포켓몬 | - | 2026-12-17 | - |
| [피쿠샵 LIVE](https://www.youtube.com/channel/UCpiXUWvYtUqmBm3y66feqLw) | ID UCpiXUWv | KR | 326 | 오리파 | 포켓몬, 원피스 | 2026-12-16 | 2026-12-16 | - |
| [MayoTCG](https://www.youtube.com/channel/UCbfctUShsIlPJI0-L3xCslQ) | ID UCbfctUS | KR | 296 | 브레이크 | 포켓몬, 원피스 | 2026-12-17 | 2026-12-17 | - |
| [모두의TCG](https://www.youtube.com/channel/UClwi2yYOpJQAIhQ8WsOfb-Q) | ID UClwi2yY | KR | 294 | 오리파 | 포켓몬, 원피스, 치이카와·먼작귀 | 2026-12-17 | 2026-12-17 | https://open.kakao.com/o/gcW3EMHi |
| [카드깡](https://www.youtube.com/channel/UCxfWm0Xyheqf6MEWt3628ew) | ID UCxfWm0X | KR | 250 | 언박싱·개봉 | 포켓몬, 유희왕, 산리오 | - | 2026-12-17 | - |
| [残金ポケカしかチャンネル](https://www.youtube.com/channel/UCq71Art5c4kkNpTyJfTKeCA) | ID UCq71Art | JP | 248 | 오리파 | 포켓몬, 원피스, 가챠·캡슐 | - | 2026-12-16 | - |
| [あっきーのポケカ開封部屋](https://www.youtube.com/channel/UCqtvHiv6C2Ns1kRXw4n75VA) | ID UCqtvHiv | JP | 223 | 오리파 | 포켓몬 | - | 2026-12-17 | - |
| [TCG korea](https://www.youtube.com/channel/UCzHhcKyIqx2wy9o6e4iszUw) | ID UCzHhcKy | KR | 194 | 언박싱·개봉 | 포켓몬, 원피스, 치이카와·먼작귀 | 2026-12-07 | 2026-12-07 | - |
| [福ろう](https://www.youtube.com/channel/UCfaO4L12UzFEvVjGLWWQlDg) | ID UCfaO4L1 | JP | 174 | 오리파 | 포켓몬 | - | 2026-12-17 | - |
| [TCG-JOIN](https://www.youtube.com/channel/UCP04q4Sp1ETVa5_bhEHQ3Sg) | ID UCP04q4S | KR | 138 | 오리파 | 포켓몬, 원피스, 건프라·프라모델 | 2026-09-25 | 2026-10-03 | https://open.kakao.com/o/gMSDiSGi |
| [히트존카드샵](https://www.youtube.com/channel/UCVR-crrKfQBePxfsi_iFFiQ) | ID UCVR-crr | KR | 117 | 오리파 | 포켓몬 | 2026-11-27 | 2026-12-09 | https://hitzonecard.com/ |
| [포케츄](https://www.youtube.com/channel/UCef6jq95HUjh664ROh6ntIg) | ID UCef6jq9 | KR | 113 | 오리파 | 포켓몬, 원피스, 치이카와·먼작귀 | 2026-12-17 | 2026-12-17 | https://luckypoke.imweb.me/pokechu, https://open.kakao.com/o/gicI2uXi |
| [TCGGO](https://www.youtube.com/channel/UCICDJWq7S1EX2u0PAkd4ezQ) | ID UCICDJWq | KR | 85 | 언박싱·개봉 | 포켓몬, 원피스, 드래곤볼, 주술회전·귀멸·하이큐 | 2026-10-25 | 2026-10-25 | - |
| [Rush!](https://www.youtube.com/channel/UCaX_XaCYTvSZPUKuzhk3RAA) | ID UCaX_XaC | KR | 31 | 오리파 | 포켓몬 | 2026-12-17 | 2026-12-17 | - |
| [allpoone](https://www.youtube.com/channel/UCgS6dIAOmp0CiUj-uVSuFAg) | ID UCgS6dIA | KR | 22 | 오리파 | 포켓몬, 원피스, LP·음반 | 2026-12-17 | 2026-12-17 | https://allpoone.github.io/cards/ |

## 3.2 ② TCG — 원피스 카드

**채널 11개** · 국내 4 · 일본 7 · 기타 0 · 라이브 확인 5 · 구독자 중위 7,720


**① 방식** — 포켓몬과 동일한 오리파·박스깡 구조에 OP(원피스) 박스·트러스트팩·리더 카드를 얹는다. 일본에서는 ワンピースカード専用オリパ(전용 오리파 사이트·앱)가 별도로 발달했고, 국내 채널은 포켓몬과 병행하는 경우가 대부분이다.
**② 단가·수익구조** — 박스 단가가 포켓몬보다 높고 재판(재출고)이 잦아 시세 변동이 크다. 국내 채널은 9,900원~50,000원 1구 구성이 확인된다. 일본 전용 오리파는 1회 500~2,000엔대 소액 회전이 중심이다.
**③ 타깃** — 원피스 IP 팬덤 + TCG 투자층. 일본은 20~30대 직장인, 국내는 포켓몬 유입층이 겹친다.
**④ 주의** — 재판·재출고 정보를 사실과 다르게 홍보하면 기만 표시가 된다. 병행수입(일판)과 정품 유통 구분, 미개봉 보장 문구를 사전에 명시해야 한다.


| 채널 | 핸들 / 채널ID | 국가 | 구독자 | 유형 | 세부 품목 | 최근 라이브 | 최근 활동 | 판매링크 |
|---|---|---|---:|---|---|---|---|---|
| [わいTV](https://www.youtube.com/channel/UCeNkNMrslmDGlb9DIat_W7Q) | ID UCeNkNMr | JP | 75,500 | 오리파 | 포켓몬, 원피스 | - | 2026-12-16 | https://store.line.me/stickershop/product/17699102, https://waitv.base.shop/ |
| [みもカードゲームTV](https://www.youtube.com/channel/UCHE7CYfCfNrZPO1GYNoWHBw) | ID UCHE7CYf | JP | 28,000 | 오리파 | 포켓몬, 원피스, F1, 가챠·캡슐 | - | 2026-12-16 | https://mobile.twitter.com/mimo_card7, https://www.tiktok.com/@mimo_card7?_t=8f1uqk0p3cV&_r=1 |
| [TCG-LIVE](https://www.youtube.com/channel/UCy5Gl6lQpZckyNzWTTSTS-g) | ID UCy5Gl6l | KR | 13,600 | 오리파 | 포켓몬, 원피스 | 2026-12-17 | 2026-12-17 | - |
| [勇者トロのトロパチch](https://www.youtube.com/channel/UCa-mSqCke6RtpU42TZm8Rbw) | ID UCa-mSqC | JP | 10,900 | 오리파 | 포켓몬, 원피스 | - | 2026-12-16 | https://kick.com/toro72, https://x.com/toro_YouTube |
| [ポケホス社長⚡](https://www.youtube.com/channel/UCVbOZnAGcw0jJcNlQBbsoFQ) | ID UCVbOZnA | JP | 7,860 | 오리파 | 포켓몬, 원피스, 이치방쿠지 | - | 2026-12-16 | https://fanme.link/@pokehosushacho |
| [포케깡 TCG](https://www.youtube.com/channel/UCy8zjSD_4UZJQEiBpfynVDg) | ID UCy8zjSD | KR | 7,720 | 오리파 | 포켓몬 | 2026-12-17 | 2026-12-17 | - |
| [きらり社長【毎日オリパ生活】](https://www.youtube.com/channel/UC_IIvxA2064KkwMIVLv1G2w) | ID UC_IIvxA | JP | 3,480 | 오리파 | 포켓몬, 원피스 | - | 2026-12-15 | - |
| [にゃんぱ巣](https://www.youtube.com/channel/UCpLkUk3HCvc7w3RxoejrRWQ) | ID UCpLkUk3 | JP | 2,380 | 오리파 | 포켓몬, 원피스, 이치방쿠지, 가챠·캡슐 | 2026-12-15 | 2026-12-16 | https://x.com/QYq5QbDFlq9e3mY?t=Z7SRQ0wIv2_T-asTxRz2EA&s=09 |
| [パンパンダイ](https://www.youtube.com/channel/UClsQ-dOEPsh1WZWj-8a39zQ) | ID UClsQ-dO | JP | 281 | 오리파 | 원피스, 드래곤볼 | - | 2026-12-10 | - |
| [한량TCG](https://www.youtube.com/channel/UCMq-NML9dAQH4xRre5bb8sQ) | ID UCMq-NML | KR | 100 | 언박싱·개봉 | 포켓몬, 원피스 | 2026-12-16 | 2026-12-16 | https://hanryangtcg.shop |
| [디깅스토어](https://www.youtube.com/channel/UC9AOQs2mgZg3HKk0A9gAhPg) | ID UC9AOQs2 | KR | 37 | 언박싱·개봉 | 포켓몬, 원피스, 인형뽑기·룰렛 | 2026-12-17 | 2026-12-17 | https://diggingstore.com/product/detail.html?product_no=88, https://diggingstore.com |

## 3.3 ③ TCG — 유희왕·MTG·디지몬·바이스슈발츠·홀로라이브 등

**채널 36개** · 국내 12 · 일본 16 · 기타 8 · 라이브 확인 17 · 구독자 중위 1,190


**① 방식** — 유희왕·MTG·디지몬·바이스슈발츠·홀로라이브·드래곤볼 등 타이틀별 오리파·카톤 브레이크, 그리고 일본형 オリパ(블록 오리파·자물쇠 오리파·스크래치). 채널 대부분이 특정 타이틀 전용이 아니라 "TCG 종합"으로 여러 타이틀을 섞는다.
**② 단가·수익구조** — 타이틀별 카드 시세 차이가 곧 마진이다. MTG·유희왕은 빈티지 싱글가가 높아 고단가(1구 5만원 이상) 구좌가 성립하고, 디지몬·바이스슈발츠는 저단가 회전(1구 1,000~5,000원)이 중심이다. 일본 온라인 오리파는 1회 100~1,000엔 소액 결제 + 포인트 회수 구조가 표준.
**③ 타깃** — 타이틀 고정 팬덤. 국내는 유희왕·홀로라이브, 일본은 遊戯王·ワンピース·ポケカ가 축.
**④ 주의** — 일본 오리파는 2026년 9월 구매자 38명이 운영사 5곳을 상대로 약 2억 7,300만엔 손해배상 소송을 냈고(허위 확률·환원율 표시), 소비자청 조사 신청까지 갔다. 확률·환원율 표시는 어느 나라에서도 그대로 리스크다. 포인트 회수(재투입) 구조는 국내에서 사행성 판단을 가르는 지점이다.


| 채널 | 핸들 / 채널ID | 국가 | 구독자 | 유형 | 세부 품목 | 최근 라이브 | 최근 활동 | 판매링크 |
|---|---|---|---:|---|---|---|---|---|
| [みさわ](https://www.youtube.com/channel/UCxc0F7BSsl3d4V2aoietV9A) | ID UCxc0F7B | JP | 483,000 | 오리파 | 포켓몬, 유희왕 | - | 2026-12-13 | https://x.com/misawa338338 |
| [Roboskillz](https://www.youtube.com/channel/UCIEiOOZQHwjB7ydEw8AHlYw) | ID UCIEiOOZ | US | 182,000 | 브레이크 | 포켓몬, 원피스, 유희왕, 디지몬 | 2026-12-17 | 2026-12-17 | - |
| [クローブオリパ](https://www.youtube.com/channel/UCUp1tHgiC-2_XFgQHV5duMg) | ID UCUp1tHg | JP | 126,000 | 오리파 | - | - | 2026-12-17 | https://x.com/search?q=%23クローブオリパ当選報告&f=live |
| [こたろー【トレカ相場】](https://www.youtube.com/channel/UCjaii4c33m79TFpx_TvNiWw) | ID UCjaii4c | JP | 76,600 | 언박싱·개봉 | 포켓몬, 원피스, 드래곤볼, 치이카와·먼작귀 | - | 2026-12-16 | - |
| [춘장덕후](https://www.youtube.com/channel/UCa16iNO_60svjzZglHhRoZA) | ID UCa16iNO | KR | 71,900 | 언박싱·개봉 | 유희왕, 디지몬 | 2026-12-09 | 2026-12-12 | - |
| [Cothern Cards](https://www.youtube.com/channel/UC2pPzGZPkWZAOsJOoK1Ez1g) | ID UC2pPzGZ | US | 24,700 | 언박싱·개봉 | MTG, 레트로 게임·콘솔 | 2026-12-11 | 2026-12-16 | - |
| [RenのTCGチャンネル](https://www.youtube.com/channel/UCWh9Ikm3Eot7KWFWhaecW8w) | ID UCWh9Ikm | JP | 18,000 | 오리파 | 유희왕, LP·음반 | - | 2026-12-11 | https://fansfer.p-dlt.com/4uxhtPq0Tzelpruh9E9rnZBkIo13 |
| [오로치CH](https://www.youtube.com/channel/UCygE_VEjtO1INSj8g4x193A) | ID UCygE_VE | KR | 16,700 | 언박싱·개봉 | 유희왕, MTG, 디지몬 | - | 2026-12-13 | - |
| [Chomps Live Breaks](https://www.youtube.com/channel/UCQWYNJixoWi4emUuJW2LInA) | ID UCQWYNJi | US | 14,600 | 브레이크 | 포켓몬, 야구, 농구, 축구 | 2026-12-16 | 2026-12-16 | - |
| [トレカ仮面](https://www.youtube.com/channel/UCyFf6HUq8z2hGXprOCcAfWw) | ID UCyFf6HU | JP | 13,600 | 언박싱·개봉 | 포켓몬, 원피스, 드래곤볼 | 2026-12-11 | 2026-12-16 | - |
| [트레이너스TRAINERS](https://www.youtube.com/channel/UCppAMDoBLvXh57GXi5ZsjMg) | ID UCppAMDo | KR | 6,040 | 뽑기·가챠 | 포켓몬, 원피스, 바이스슈발츠, 치이카와·먼작귀 | - | 2026-12-01 | - |
| [랭킹형](https://www.youtube.com/channel/UCCOgDfzhqrvwC-TNNGBsxGg) | ID UCCOgDfz | KR | 3,920 | 오리파 | 포켓몬, 원피스 | 2026-12-17 | 2026-12-17 | - |
| [よっちゃんねる【トレカ開封】](https://www.youtube.com/channel/UC2bVgNJRgN0HubWtjJJRJXg) | ID UC2bVgNJ | JP | 2,190 | 오리파 | 포켓몬, 원피스, 유희왕 | - | 2026-12-17 | - |
| [까사 CASA TCG](https://www.youtube.com/channel/UCEZ1DbrkB4WB9JQFNTQvEYA) | ID UCEZ1Dbr | KR | 2,120 | 언박싱·개봉 | 포켓몬, 원피스, 우마무스메, 치이카와·먼작귀 | 2026-12-17 | 2026-12-17 | - |
| [리뚜 TCG](https://www.youtube.com/channel/UC7VPDtvZ6gpjjhG_08Po1Lw) | ID UC7VPDtv | KR | 1,520 | 오리파 | 포켓몬, 원피스 | 2026-12-17 | 2026-12-17 | - |
| [この.](https://www.youtube.com/channel/UCLBHicqDc5kVV7ftwWiq8HA) | ID UCLBHicq | JP | 1,400 | 언박싱·개봉 | - | - | 2026-12-15 | - |
| [ゲーまに!](https://www.youtube.com/channel/UCX2tYUzia3wCOx8wC5Mvi8g) | ID UCX2tYUz | JP | 1,330 | 오리파 | 유희왕, 바이스슈발츠, 가챠·캡슐 | - | 2026-12-13 | - |
| [카드까는누나](https://www.youtube.com/channel/UC-f1fijFeXmuq3d4qkoBvBA) | ID UC-f1fij | KR | 1,300 | 언박싱·개봉 | 포켓몬, 원피스, 유희왕, 드래곤볼 | 2026-12-17 | 2026-12-17 | - |
| [포케러시TCG](https://www.youtube.com/channel/UC1-SLjlE6j8xwiQNgTDlFRw) | ID UC1-SLjl | KR | 1,080 | 오리파 | 포켓몬, 원피스, 바이스슈발츠 | 2026-12-16 | 2026-12-16 | https://pokerushgo777.co.kr/, https://www.instagram.com/pokerush2026 |
| [莉白白羽](https://www.youtube.com/channel/UCUndOCYt6nF0c9EoTl1S_oA) | ID UCUndOCY | JP | 1,030 | 오리파 | 포켓몬, 원피스, 바이스슈발츠, 홀로라이브 | - | 2026-10-06 | - |
| [YahMon](https://www.youtube.com/channel/UCvFnEQ1fL780k3AIop1s9ww) | ID UCvFnEQ1 | 미표기 | 940 | 언박싱·개봉 | 야구 | 2026-12-15 | 2026-12-15 | - |
| [MagicTheGatheringUK](https://www.youtube.com/channel/UCPn_Hlxge5NuFQFyYMSY-gA) | ID UCPn_Hlx | GB | 765 | 언박싱·개봉 | MTG | - | 2026-12-02 | - |
| [레어드랍 TCG ](https://www.youtube.com/channel/UC7pKTH4L9kFGbIsCaP23PCw) | ID UC7pKTH4 | KR | 671 | 오리파 | 포켓몬, 원피스 | 2026-12-16 | 2026-12-16 | - |
| [Romania Collects](https://www.youtube.com/channel/UCqOKKUnFS8X9PB15QUUAM6A) | ID UCqOKKUn | 미표기 | 570 | 브레이크 | 농구 | 2026-12-16 | 2026-12-16 | - |
| [선택장애 노말남](https://www.youtube.com/channel/UCZvE63E6zjHx8_ngR305VKA) | ID UCZvE63E | KR | 459 | 언박싱·개봉 | 유희왕 | - | 2026-11-15 | - |
| [도파민TCG](https://www.youtube.com/channel/UCpPN8M5duL1H42qy9NJegBA) | ID UCpPN8M5 | KR | 255 | 오리파 | 포켓몬, 원피스, 바이스슈발츠, 치이카와·먼작귀 | 2026-12-17 | 2026-12-17 | - |
| [BalticRips](https://www.youtube.com/channel/UCCH7Z2_-TeuFErIavYr37nQ) | ID UCCH7Z2_ | 미표기 | 167 | 브레이크 | 야구, 하키, F1, UFC | 2026-12-15 | 2026-12-15 | - |
| [はなꕤ収集癖ママのkawaii♡コレクション部屋](https://www.youtube.com/channel/UCosoXLWVvQDyg3bqUunPOWg) | ID UCosoXLW | JP | 150 | 언박싱·개봉 | 산리오, 아크릴·캔뱃지 | - | 2026-12-17 | - |
| [20代独身オタクの日記](https://www.youtube.com/channel/UCa80GGd-FCAhQohZDSq1-Gw) | ID UCa80GGd | JP | 139 | 언박싱·개봉 | 포켓몬, 바이스슈발츠 | - | 2026-10-28 | - |
| [リツコ](https://www.youtube.com/channel/UC3eDj9cKuiGiXx-vhQEsU2A) | ID UC3eDj9c | JP | 138 | 뽑기·가챠 | 가챠·캡슐 | - | 2026-12-09 | - |
| [オリパ職人チャンネル【公認】【切り抜き】](https://www.youtube.com/channel/UC_nXNOcxvANnCf2P20OCO2Q) | ID UC_nXNOc | JP | 88 | 오리파 | - | - | 2026-12-17 | - |
| [에테르TV](https://www.youtube.com/channel/UCXarhLW_TWSmfq-1etwtCeA) | ID UCXarhLW | KR | 85 | 뽑기·가챠 | 포켓몬, 유희왕, 가챠·캡슐 | 2026-11-29 | 2026-11-29 | - |
| [無職 nou](https://www.youtube.com/channel/UCW2yxHArs9RHfbKOhBgqzaw) | ID UCW2yxHA | JP | 61 | 오리파 | 포켓몬, 유희왕 | - | 2026-12-15 | - |
| [TCG専門キングダム](https://www.youtube.com/channel/UCntUGPB2WHhyTP2JEL9xIag) | ID UCntUGPB | JP | 9 | 오리파 | 포켓몬, 유희왕, 우마무스메 | - | 2026-12-16 | - |
| [でーち_ワンピカ](https://www.youtube.com/channel/UCt498xZU6CWlcEMvEXRJ6TA) | ID UCt498xZ | JP | 7 | 오리파 | - | - | 2026-12-17 | - |
| [Cardboard Magic](https://www.youtube.com/channel/UCVot-OHt8h6OSgMiN5TNrxw) | ID UCVot-OH | 미표기 | 4 | 브레이크 | - | 2026-12-16 | 2026-12-16 | - |

## 3.4 ④ 스포츠카드 브레이크 (야구·농구·미식축구·축구·하키·F1·UFC)

**채널 40개** · 국내 8 · 일본 1 · 기타 31 · 라이브 확인 33 · 구독자 중위 7,315


**① 방식** — 브레이크(break). ㉮ PYT/PYS: 팀·선수를 지정해 스팟을 판매. ㉯ 랜덤 스팟·히트 드래프트: 스팟을 무작위 배정하거나 힛 카드 순서대로 역배정. ㉰ 케이스 브레이크: 케이스(수십 박스) 단위 분할. ㉱ 미스터리팩: 39,900원팩 100개 중 30개 힛 같은 확률형 구성. 해외는 Whatnot·Fanatics Live·eBay Live가 채널이자 판매 채널이고, 국내는 카드숍(하비코리아·핫컬렉 등)이 KBO·EPL·NBA 세트로 진행한다.
**② 단가·수익구조** — 해외는 스팟을 달러로 쪼개 팔고(박스 원가 대비 스팟 총액이 마진), 국내는 세트 단위로 묶어 판다. 수익은 `스팟 판매총액 − 박스 원가`에 플랫폼 수수료·국제배송이 붙는다. Whatnot은 2025년 라이브 GMV 8억 달러(전년 2배), 라이브커머스 시장 약 220억 달러의 60%를 차지하고, 미국에서만 월 640만 장의 스포츠카드가 거래된다. 해외는 "플랫폼 안에서 방송+결제"가 끝나 국내 채널보다 수익 구조가 단순하다.
**③ 타깃** — 미국 30~50대 스포츠 팬 + 리셀러. 국내는 KBO·EPL 팬덤이지만 절대 규모가 작다(실측 40개 중 국내 8개).
**④ 주의** — 주(state)·국가별 추첨·경품 규정 차이, 미성년자 참여 제한, 스팟 배정의 무작위성 입증(히트 드래프트 순서 공개)이 쟁점. 국내는 스포츠카드 자체 시장이 얇아 재고 회전이 느리다.


| 채널 | 핸들 / 채널ID | 국가 | 구독자 | 유형 | 세부 품목 | 최근 라이브 | 최근 활동 | 판매링크 |
|---|---|---|---:|---|---|---|---|---|
| [Stryker Breaks](https://www.youtube.com/channel/UCI5JLo3xmpXNPm_gky5klcA) | ID UCI5JLo3 | US | 169,000 | 브레이크 | 야구, 농구, 미식축구 | 2026-12-16 | 2026-12-16 | https://www.patreon.com/user?u=22437734 |
| [RunGoodLife](https://www.youtube.com/channel/UCWXCL5ubemT6mbA5GSM5GaA) | ID UCWXCL5u | US | 90,000 | 브레이크 | 야구, 농구, 미식축구 | 2026-12-16 | 2026-12-16 | http://www.rungoodlife.com, https://linktr.ee/rungoodlife |
| [LaytonSportsCards](https://www.youtube.com/channel/UCJ9v1a6TH9iN1Gl5TqEvzRw) | ID UCJ9v1a6 | US | 74,500 | 브레이크 | 야구, 농구, 축구, 하키 | 2026-12-16 | 2026-12-16 | - |
| [Acme Packs](https://www.youtube.com/channel/UCi3lYFRfVlXsYCzNtlTOP5A) | ID UCi3lYFR | US | 34,400 | 브레이크 | 야구, 농구 | 2026-12-16 | 2026-12-16 | - |
| [Burton Breaks](https://www.youtube.com/channel/UCIkl5YOskOJKhOldMvUir7Q) | ID UCIkl5YO | 미표기 | 32,600 | 브레이크 | 야구, 농구, 미식축구 | 2026-12-17 | 2026-12-17 | - |
| [Bob's Japan](https://www.youtube.com/channel/UCUUTHem83XVDJXF4eDIxoRA) | ID UCUUTHem | JP | 31,500 | 언박싱·개봉 | 포켓몬, 원피스, 유희왕, 홀로라이브 | 2026-12-16 | 2026-12-16 | https://bobs-japan.square.site/ |
| [GP Sports Cards](https://www.youtube.com/channel/UC_r23ILOYKMgrwF5--zO3oQ) | ID UC_r23IL | 미표기 | 27,000 | 브레이크 | 하키 | 2026-12-17 | 2026-12-17 | - |
| [Steel City Collectibles](https://www.youtube.com/channel/UCk7tzQtTjl8gZ_Dc9FpvZ-w) | ID UCk7tzQt | US | 26,200 | 브레이크 | 원피스, 야구, 농구, 미식축구 | 2026-12-16 | 2026-12-17 | - |
| [Soccer Breakers FC](https://www.youtube.com/channel/UCFLbe7OLu8v9taVDZxydqmQ) | ID UCFLbe7O | US | 23,300 | 브레이크 | 야구, 축구 | 2026-12-16 | 2026-12-17 | https://soccerbreakersfc.com/ |
| [Hobby Legends](https://www.youtube.com/channel/UC18DbVup8vtTn0mhe5sapAw) | ID UC18DbVu | 미표기 | 16,700 | 언박싱·개봉 | 야구, 농구 | 2026-12-16 | 2026-12-16 | http://www.ebay.com/sch/hobby_legends/m.html?_nkw=&_armrs=1&_ipg=&_from=&rt=nc&_dmd=1 |
| [FireHandCards](https://www.youtube.com/channel/UCETc4FyfADGzg3vTTww-Qew) | ID UCETc4Fy | US | 15,800 | 브레이크 | 야구, 농구 | 2026-12-16 | 2026-12-17 | https://firehandcards.com/ |
| [DYNASTY BREAKS](https://www.youtube.com/channel/UCkcE2R67zxAkoDoTemkqnsw) | ID UCkcE2R6 | US | 13,800 | 브레이크 | 야구, 농구, 미식축구 | 2026-12-11 | 2026-12-12 | - |
| [데이브레이크 / Daybreak](https://www.youtube.com/channel/UCcQkTEhyjjD60DJey-gGTAQ) | ID UCcQkTEh | KR | 13,700 | 브레이크 | 원석·크리스탈, K-POP 앨범·포카 | - | 2026-12-17 | - |
| [Spinus](https://www.youtube.com/channel/UC9V46vW7zqHEVzHRdln90zQ) | ID UC9V46vW | GR | 12,600 | 언박싱·개봉 | 야구, 농구, 미식축구 | 2026-12-17 | 2026-12-17 | - |
| [Bomber Sports Cards](https://www.youtube.com/channel/UC7f-c3Zyqs_-L8dMW2uO7-Q) | ID UC7f-c3Z | US | 11,700 | 브레이크 | 야구, 농구, 축구 | 2026-12-17 | 2026-12-17 | - |
| [TOPP TIER BREAKS](https://www.youtube.com/channel/UC5_JMGMVAjHiufVju55fT6A) | ID UC5_JMGM | US | 9,550 | 언박싱·개봉 | 야구, 하키 | 2026-12-17 | 2026-12-17 | - |
| [Cajun Breaker](https://www.youtube.com/channel/UCzHcm9GuQEunW6oCjYh_13Q) | ID UCzHcm9G | 미표기 | 9,480 | 랜덤박스 | 야구 | 2026-12-16 | 2026-12-17 | - |
| [CloutsnChara Sports Cards](https://www.youtube.com/channel/UCM1CnVA0viwqwoK3lAJ7clA) | ID UCM1CnVA | CA | 9,430 | 브레이크 | 야구, 하키 | 2026-12-16 | 2026-12-17 | - |
| [718 Breaks](https://www.youtube.com/channel/UCLGwtWJbQfWReI5fn7bYQlw) | ID UCLGwtWJ | 미표기 | 8,630 | 브레이크 | - | 2026-12-17 | 2026-12-17 | https://www.ebay.com/str/718breaks |
| [핫컬렉](https://www.youtube.com/channel/UChNn1BCGIDEajP8edTasyew) | ID UChNn1BC | KR | 7,450 | 브레이크 | 포켓몬, 야구 | 2026-11-05 | 2026-12-11 | - |
| [Passtime Breaks](https://www.youtube.com/channel/UCT1bENe_8uhjriCi2NrhpvA) | ID UCT1bENe | US | 7,180 | 랜덤박스 | 야구, 농구 | 2026-12-17 | 2026-12-17 | - |
| [The Clubhouse](https://www.youtube.com/channel/UCDBe555cqPfDWsIx0b-pJQQ) | ID UCDBe555 | US | 7,030 | 언박싱·개봉 | 야구, 농구, 하키, F1 | 2026-12-16 | 2026-12-17 | - |
| [Father & Sons Sports Cards](https://www.youtube.com/channel/UCYwfxFV1y0zs_A8Fsecv4Dg) | ID UCYwfxFV | US | 5,580 | 브레이크 | 야구, 농구 | 2026-12-17 | 2026-12-17 | - |
| [Golden Goal Breaks](https://www.youtube.com/channel/UCwR2i4Uzrzz44RkKWYWl4Fg) | ID UCwR2i4U | US | 4,470 | 브레이크 | - | 2026-12-15 | 2026-12-15 | - |
| [KC Card Connection](https://www.youtube.com/channel/UCAm0ZHoWvrPbkPpuPPL8WYg) | ID UCAm0ZHo | US | 3,740 | 브레이크 | 포켓몬, 야구, LP·음반 | 2026-12-17 | 2026-12-17 | - |
| [TFFBreaksLive](https://www.youtube.com/channel/UCQroLsV1WdDklVKdrYfXZ3g) | ID UCQroLsV | GB | 3,580 | 브레이크 | 야구, 농구, 축구, F1 | 2026-12-15 | 2026-12-16 | - |
| [P -Sportscards24](https://www.youtube.com/channel/UCOaUoH5Z0wXw4K-qgMpHvNQ) | ID UCOaUoH5 | US | 3,510 | 브레이크 | 야구, 미식축구 | 2026-12-16 | 2026-12-17 | https://www.ebay.com/usr/p-sportscards24, https://www.facebook.com/share/g/16VEXHqT3F/ |
| [셔플셀렉션-Shuffle Selection TCG](https://www.youtube.com/channel/UCwd4e6pOhYB01SiMgIA-lrA) | ID UCwd4e6p | KR | 2,920 | 언박싱·개봉 | 포켓몬, 원피스, 바이스슈발츠, 야구 | 2026-12-17 | 2026-12-17 | https://aaiden.co.kr |
| [The Sports Connection](https://www.youtube.com/channel/UCaCooYp4n9UTI-piZc1s_NQ) | ID UCaCooYp | US | 2,670 | 랜덤박스 | 포켓몬, 야구, 농구, LP·음반 | 2026-12-15 | 2026-12-15 | https://sportsconnectionpa.com/, https://www.instagram.com/sports.connection.cards/ |
| [Replay Sports Cards](https://www.youtube.com/channel/UCwKzW0pSQ3qJSxAfRamhHaw) | ID UCwKzW0p | 미표기 | 2,620 | 브레이크 | 야구, 농구, 축구 | 2026-12-16 | 2026-12-16 | - |
| [Blez Pop](https://www.youtube.com/channel/UCEm3YZaEIYYsp_brwTr93-A) | ID UCEm3YZa | US | 2,610 | 랜덤박스 | 야구, 하키 | 2026-12-15 | 2026-12-16 | https://theblez.com/blezpop |
| [backyardbreaksdailyyy](https://www.youtube.com/channel/UCzqD155oSaiUrv1BHFTYedQ) | ID UCzqD155 | PH | 538 | 브레이크 | - | - | 2026-12-08 | https://linktr.ee/backyardbreaks?utm_source=linktree_profile_share&ltsid=aad84592-a519-4572-8af3-e048ebf5ff6c |
| [방구석 여포 브레이크](https://www.youtube.com/channel/UCJttG1CptrTk5L1cdz5oedw) | ID UCJttG1C | KR | 277 | 브레이크 | 포켓몬, 원피스, 유희왕, 야구 | 2026-12-16 | 2026-12-16 | - |
| [하비코리아 분당서현점](https://www.youtube.com/channel/UCgMlZ5TEZWU_52SIxoa86zg) | ID UCgMlZ5T | KR | 237 | 언박싱·개봉 | - | 2026-12-16 | 2026-12-16 | - |
| [하비코리아 부산점](https://www.youtube.com/channel/UChUvp2IDQSxzJsXg1Vaa60Q) | ID UChUvp2I | KR | 181 | 언박싱·개봉 | - | - | 2026-12-17 | - |
| [realsoccerbreaker](https://www.youtube.com/channel/UCJdTbjQQ8gkRrUAea6Y2q3g) | ID UCJdTbjQ | KR | 166 | 언박싱·개봉 | 야구, 축구 | - | 2026-12-10 | https://www.instagram.com/realsoccerbreaker?igsh=MTFtMmM3MjhjcnpwYg== |
| [유진 BREAKS](https://www.youtube.com/channel/UCn79USBn_XcGtx-JHWn7FmA) | ID UCn79USB | KR | 134 | 뽑기·가챠 | 포켓몬, 원피스, 야구 | 2026-08-31 | 2026-08-31 | - |
| [BackYardBreaksHitsss](https://www.youtube.com/channel/UCF4CCyRaooCOQKE0b66Fc6g) | ID UCF4CCyR | 미표기 | 103 | 브레이크 | 농구 | - | 2026-12-16 | - |
| [BBreak_Pulls](https://www.youtube.com/channel/UCnyuoKPJutddg9yYNoM-9ug) | ID UCnyuoKP | 미표기 | 99 | 브레이크 | - | - | 2026-12-16 | - |
| [BackyardBreaksDailyHit](https://www.youtube.com/channel/UCpfw2845Lm0FX3vArumXdEg) | ID UCpfw284 | 미표기 | 70 | 언박싱·개봉 | - | - | 2026-12-12 | https://linktr.ee/backyardbreaks?utm_source=linktree_profile_share&ltsid=aad84592-a519-4572-8af3-e048ebf5ff6c |

## 3.5 ⑤ 아트토이·블라인드박스·인형 랜덤박스 (팝마트·라부부·노미·베이비쓰리)

**채널 53개** · 국내 50 · 일본 1 · 기타 2 · 라이브 확인 41 · 구독자 중위 1,290


**① 방식** — 정품 블라인드박스·랜덤박스 대리 개봉. ㉮ 시리즈 박스(6~12개입) 오픈런형 라이브, ㉯ 랜덤박스(가격대별 구성) 판매 후 방송에서 개봉, ㉰ 인형뽑기·집게형 대리뽑기 결합, ㉱ 한정판·시크릿 추첨 이벤트.
**② 단가·수익구조** — 팝마트 블라인드박스 1개입 20,000원·6개입 케이스 71,000원(KREAM 시세), 라부부 하이라이트 시리즈 정가는 21,000원→2025년 11월 24,000원으로 인상됐다. 실측 방송에서는 인형·한정판을 25,000원·50,000원·55,000원에 양도하는 사례(스타월드)가 보인다. 수익은 정품 소매 마진 + 시크릿·한정판 리셀 차익. 2025년 라부부는 정가 21,000원 제품이 리셀 170,000원까지 뛰었다가 2025-12 26,000원으로 내려앉았다 — 리셀 기대수익이 사라지면 랜덤박스 판매도 같이 꺾인다는 걸 보여준 사례다.
**③ 타깃** — 10~30대 여성 중심(국내 채널 대부분이 여성 진행자·감성 라이브). 캐릭터 소비 + 꾸미기(다꾸) 수요.
**④ 주의** — 위조품이 가장 큰 리스크. 2025-11 관세청이 해외에서 들어온 가짜 라부부 키링 5점을 검사해 2점에서 국내 기준 344배 DEHP(가소제)를 검출했다. 정품 QR·시리얼 인증 루트를 안내해야 하고, "정품" 표기만으로는 부족하다. 미성년자 결제 취소 고지(전자상거래법 13조③)도 필요하다.


| 채널 | 핸들 / 채널ID | 국가 | 구독자 | 유형 | 세부 품목 | 최근 라이브 | 최근 활동 | 판매링크 |
|---|---|---|---:|---|---|---|---|---|
| [베베픽](https://www.youtube.com/channel/UCUmet76Q-sAEkTwBwEOn8sg) | ID UCUmet76 | KR | 35,600 | 뽑기·가챠 | 노미·베이비쓰리, 인형뽑기·룰렛 | 2026-12-17 | 2026-12-17 | - |
| [베베픽플러스](https://www.youtube.com/channel/UCaj_w5UAMzh_rgd6ioI83xA) | ID UCaj_w5U | KR | 18,000 | 뽑기·가챠 | 노미·베이비쓰리, 인형뽑기·룰렛 | 2026-12-17 | 2026-12-17 | - |
| [나나코어 - 1호점](https://www.youtube.com/channel/UCCclr8k7u5Twvfh5b8zLDgg) | ID UCCclr8k | KR | 13,700 | 쿠지 | 노미·베이비쓰리, 산리오, 이치방쿠지 | 2026-12-16 | 2026-12-16 | - |
| [지니가비](https://www.youtube.com/channel/UCyoSZ3bQTRJ2egw2yNGF5VA) | ID UCyoSZ3b | KR | 11,500 | 쿠지 | 포켓몬, 산리오, 레고·미니피규어, 이치방쿠지 | - | 2026-12-08 | https://m.blog.naver.com/living33house |
| [나나코어 - 2호점](https://www.youtube.com/channel/UCXEwYm7eqFUUKHcOVo7Ow-A) | ID UCXEwYm7 | KR | 6,860 | 쿠지 | 노미·베이비쓰리, 산리오, 이치방쿠지, 인형뽑기·룰렛 | 2026-12-17 | 2026-12-17 | - |
| [베베픽 공식 채널](https://www.youtube.com/channel/UCR7tENabUa8w_yAlGFIgLpw) | ID UCR7tENa | KR | 5,590 | 뽑기·가챠 | 노미·베이비쓰리, 산리오, 치이카와·먼작귀 | 2026-12-15 | 2026-12-15 | - |
| [다있쏘](https://www.youtube.com/channel/UCC0Qk4CI0C6trosppZwlxjQ) | ID UCC0Qk4C | KR | 5,060 | 랜덤박스 | 노미·베이비쓰리 | 2026-12-17 | 2026-12-17 | - |
| [맑음 때때로 VIOLETz](https://www.youtube.com/channel/UC80fEKaQXS2YnmmdD8iKIqg) | ID UC80fEKa | KR | 4,490 | 랜덤박스 | 원피스, 팝마트 | 2026-12-06 | 2026-12-06 | - |
| [👑크라운토이즈👑](https://www.youtube.com/channel/UCaxyShA4aShZnlPXKkrW0Eg) | ID UCaxyShA | KR | 3,970 | 뽑기·가챠 | 노미·베이비쓰리, 산리오, 치이카와·먼작귀, 인형뽑기·룰렛 | 2026-12-05 | 2026-12-05 | 카톡·오픈톡 |
| [크라운토이즈 [LIVE]](https://www.youtube.com/channel/UCFHtk_vZ-ZkkxV_i5fI-cGQ) | ID UCFHtk_v | KR | 3,800 | 쿠지 | 노미·베이비쓰리, 치이카와·먼작귀, 이치방쿠지, 가챠·캡슐 | 2026-12-17 | 2026-12-17 | 카톡·오픈톡 |
| [폰꾸](https://www.youtube.com/channel/UCKhocIrhIWdSRRarj58Sauw) | ID UCKhocIr | KR | 3,750 | 쿠지 | 노미·베이비쓰리, 이치방쿠지, 인형뽑기·룰렛 | 2026-12-17 | 2026-12-17 | - |
| [장또산](https://www.youtube.com/channel/UCr1Is4oFjFaX4SPMOzCRMbg) | ID UCr1Is4o | KR | 3,750 | 쿠지 | 팝마트, 라부부, 치이카와·먼작귀, 주술회전·귀멸·하이큐 | - | 2026-12-12 | - |
| [베베픽플러스 공식 채널](https://www.youtube.com/channel/UCZQnYjYysHSVufcDsteoihw) | ID UCZQnYjY | KR | 3,510 | 뽑기·가챠 | 노미·베이비쓰리, 인형뽑기·룰렛 | 2026-12-17 | 2026-12-17 | - |
| [토이픽](https://www.youtube.com/channel/UCPyQ6y5arMpvF5IP3LxAmYA) | ID UCPyQ6y5 | KR | 3,370 | 쿠지 | 노미·베이비쓰리, 산리오, 치이카와·먼작귀, 이치방쿠지 | 2026-12-16 | 2026-12-16 | - |
| [빈인더블랭크💌](https://www.youtube.com/channel/UCtv5e7A7Qvh-Gdhic9tNlOA) | ID UCtv5e7A | KR | 3,310 | 뽑기·가챠 | 포켓몬, 팝마트, 라부부, 노미·베이비쓰리 | 2026-12-17 | 2026-12-17 | - |
| [하오박스](https://www.youtube.com/channel/UCDPH2CSaJPwBwjGLwDm6kyw) | ID UCDPH2CS | KR | 3,210 | 뽑기·가챠 | 노미·베이비쓰리, 산리오, 인형뽑기·룰렛 | 2026-12-12 | 2026-12-12 | - |
| [엔돌핀](https://www.youtube.com/channel/UCkUBIehH6Ry51Si3aSbcHRQ) | ID UCkUBIeh | KR | 2,900 | 랜덤박스 | 팝마트, 노미·베이비쓰리, LP·음반 | 2026-12-17 | 2026-12-17 | 카톡·오픈톡 |
| [도도상점](https://www.youtube.com/channel/UC5IAboeaukeujydUvKHqXAg) | ID UC5IAboe | KR | 2,750 | 뽑기·가챠 | 노미·베이비쓰리, 인형뽑기·룰렛 | 2026-12-17 | 2026-12-17 | - |
| [깐따이형님bro](https://www.youtube.com/channel/UCnOQWVGgbLftjZbYqrLUkSg) | ID UCnOQWVG | KR | 2,730 | 뽑기·가챠 | - | 2026-12-15 | 2026-12-15 | https://band.us/band/86588177 |
| [Secret Cel](https://www.youtube.com/channel/UCeuBw7z0JOzA5TzgO8nQuwQ) | ID UCeuBw7z | SG | 2,650 | 언박싱·개봉 | 팝마트, LP·음반 | - | 2026-12-17 | - |
| [따와와](https://www.youtube.com/channel/UCeEsqXyDCvHtgv7Tjcatf7g) | ID UCeEsqXy | KR | 2,630 | 뽑기·가챠 | 노미·베이비쓰리, 인형뽑기·룰렛 | 2026-12-16 | 2026-12-16 | - |
| [설빙](https://www.youtube.com/channel/UCaSEO2QAPZnYoh6tucQ6IkA) | ID UCaSEO2Q | KR | 2,390 | 언박싱·개봉 | 팝마트, K-POP 앨범·포카 | - | 2026-12-16 | https://open.kakao.com/o/s9vWfveh |
| [시크삼촌](https://www.youtube.com/channel/UCDWFucSFMprsqvbJ3a1Hr8A) | ID UCDWFucS | KR | 2,100 | 랜덤박스 | 노미·베이비쓰리, 인형뽑기·룰렛 | 2026-12-17 | 2026-12-17 | https://jjgglobal.shop.blogpay.co.kr |
| [KIORU(키오루)](https://www.youtube.com/channel/UCDyzwsqBwjnvKe3WzJ4xp7w) | ID UCDyzwsq | KR | 1,550 | 언박싱·개봉 | 노미·베이비쓰리 | 2026-12-16 | 2026-12-16 | - |
| [씨미돌](https://www.youtube.com/channel/UCKaWu5PtOq-PuZithqHJjcg) | ID UCKaWu5P | KR | 1,480 | 뽑기·가챠 | 노미·베이비쓰리, 산리오, 치이카와·먼작귀, 인형뽑기·룰렛 | 2026-12-17 | 2026-12-17 | https://seemidoll.com/ |
| [뽑뽑(POPP POPP)](https://www.youtube.com/channel/UClL4sS01p76ygqyZwVU3DLg) | ID UClL4sS0 | KR | 1,320 | 뽑기·가챠 | 포켓몬, 치이카와·먼작귀, 인형뽑기·룰렛 | - | 2026-11-23 | - |
| [모니하우스](https://www.youtube.com/channel/UCT6g0zpeKlFwoCjE4UhjwyQ) | ID UCT6g0zp | KR | 1,290 | 랜덤박스 | 노미·베이비쓰리 | 2026-12-17 | 2026-12-17 | - |
| [데일리토이](https://www.youtube.com/channel/UCZ5D8nmjIWLZfVsNtw1lT2g) | ID UCZ5D8nm | KR | 1,180 | 쿠지 | 노미·베이비쓰리, 이치방쿠지, 인형뽑기·룰렛 | 2026-12-17 | 2026-12-17 | 카톡·오픈톡 |
| [버블츄](https://www.youtube.com/channel/UC6tA9AoJ58jN78QrcO5x-fw) | ID UC6tA9Ao | KR | 1,130 | 랜덤박스 | 노미·베이비쓰리 | 2026-12-17 | 2026-12-17 | - |
| [마이리틀토이](https://www.youtube.com/channel/UCnGMafudnqLFhYF09wA3LjQ) | ID UCnGMafu | KR | 962 | 랜덤박스 | 포켓몬, 디지몬, 팝마트, 노미·베이비쓰리 | 2026-12-17 | 2026-12-17 | - |
| [씨미돌시크릿](https://www.youtube.com/channel/UCEFPKhiBFipfcBl5fW_7RsQ) | ID UCEFPKhi | KR | 949 | 랜덤박스 | 노미·베이비쓰리, K-POP 앨범·포카 | 2026-12-17 | 2026-12-17 | 카톡·오픈톡 |
| [깅모지](https://www.youtube.com/channel/UCbA6qBa-Rqq9v_-WeYGBFew) | ID UCbA6qBa | KR | 805 | 뽑기·가챠 | 팝마트, 노미·베이비쓰리, 산리오, 인형뽑기·룰렛 | 2026-12-17 | 2026-12-17 | - |
| [팅글샵_나라](https://www.youtube.com/channel/UC1LX6z6WxprXPcj3TKPOqDg) | ID UC1LX6z6 | KR | 796 | 랜덤박스 | 노미·베이비쓰리 | 2026-12-16 | 2026-12-16 | - |
| [스타월드](https://www.youtube.com/channel/UCkUkkLRlSsqN_DFBXux52kg) | ID UCkUkkLR | KR | 767 | 뽑기·가챠 | 포켓몬, 노미·베이비쓰리, 산리오, 인형뽑기·룰렛 | 2026-12-02 | 2026-12-02 | 카톡·오픈톡 |
| [주시수프 잡화점](https://www.youtube.com/channel/UCEoAfEUggdmyHNyY-sOLSpw) | ID UCEoAfEU | KR | 735 | 뽑기·가챠 | 산리오, 스니커즈·패션 | 2026-12-10 | 2026-12-15 | https://jucisoop-order.netlify.app/ |
| [쭈쭈뚜뚜](https://www.youtube.com/channel/UCIZ1vD1xfwoodpiq_8z0qRw) | ID UCIZ1vD1 | KR | 598 | 쿠지 | 치이카와·먼작귀, 이치방쿠지, 인형뽑기·룰렛 | - | 2026-12-15 | - |
| [뚜뚜마켓](https://www.youtube.com/channel/UCBrG9cbqkbsvU2Rkjk8Vj-A) | ID UCBrG9cb | KR | 482 | 뽑기·가챠 | 노미·베이비쓰리, 산리오 | 2026-12-17 | 2026-12-17 | - |
| [BBI MARKET](https://www.youtube.com/channel/UCaMgTRzTA4ZOcKWj-ArKgAA) | ID UCaMgTRz | KR | 391 | 뽑기·가챠 | 노미·베이비쓰리, 산리오, 치이카와·먼작귀, 인형뽑기·룰렛 | 2026-12-04 | 2026-12-04 | - |
| [토피크루](https://www.youtube.com/channel/UCGknbSd_hY5acbW41CzepqA) | ID UCGknbSd | KR | 380 | 뽑기·가챠 | 노미·베이비쓰리, 산리오, 치이카와·먼작귀 | 2026-12-16 | 2026-12-17 | - |
| [체리콩콩](https://www.youtube.com/channel/UCE0ZDApwzBDgO_Ku5PPvbUg) | ID UCE0ZDAp | KR | 317 | 뽑기·가챠 | 산리오 | - | 2026-12-17 | - |
| [k-원정로그](https://www.youtube.com/channel/UC4zGqVshPNh7FSifDj7ATvA) | ID UC4zGqVs | KR | 295 | 쿠지 | 노미·베이비쓰리, 이치방쿠지, 인형뽑기·룰렛 | - | 2026-11-26 | - |
| [마리츄](https://www.youtube.com/channel/UCD3TsK0WoKS4VwAxMk06ANw) | ID UCD3TsK0 | KR | 280 | 뽑기·가챠 | 노미·베이비쓰리, 인형뽑기·룰렛 | 2026-12-17 | 2026-12-17 | - |
| [아라 소비기록 | Kidult Ara Seoul](https://www.youtube.com/channel/UC_TFt3D7d6i5uT3Fezk73jw) | ID UC_TFt3D | KR | 277 | 랜덤박스 | F1, 팝마트, 치이카와·먼작귀 | - | 2026-12-06 | - |
| [Scarletrouge](https://www.youtube.com/channel/UCB65ALoYGN_EIYw-e2S5hlA) | ID UCB65ALo | GB | 267 | 언박싱·개봉 | 레고·미니피규어 | 2026-11-22 | 2026-12-15 | - |
| [뽑냥이](https://www.youtube.com/channel/UCYVSlfxeD_7mFZI91d4-RgA) | ID UCYVSlfx | KR | 101 | 뽑기·가챠 | 노미·베이비쓰리, 인형뽑기·룰렛 | 2026-12-17 | 2026-12-17 | - |
| [Bambouli](https://www.youtube.com/channel/UCi_U7q2dEqTL-1JFj1EEtyQ) | ID UCi_U7q2 | KR | 93 | 랜덤박스 | 노미·베이비쓰리 | 2026-12-17 | 2026-12-17 | - |
| [あくびちゃんねる。](https://www.youtube.com/channel/UCFsXqMn3dtY4xrQ6OyP9WUQ) | ID UCFsXqMn | JP | 51 | 뽑기·가챠 | 원피스, 팝마트, 가챠·캡슐 | - | 2026-12-17 | - |
| [요졍](https://www.youtube.com/channel/UCk7Mt_m4GT2bPEzIxHRyo_Q) | ID UCk7Mt_m | KR | 50 | 언박싱·개봉 | 팝마트, 치이카와·먼작귀, K-POP 앨범·포카, 인형뽑기·룰렛 | - | 2026-12-17 | - |
| [토이타운](https://www.youtube.com/channel/UCWmVUct9qpWiUCaxG_Dq2SQ) | ID UCWmVUct | KR | 45 | 쿠지 | 노미·베이비쓰리, 이치방쿠지, 인형뽑기·룰렛 | 2026-12-16 | 2026-12-16 | - |
| [루나픽 스튜디오](https://www.youtube.com/channel/UCeZ4teGLy7pi33_OXov7I9g) | ID UCeZ4teG | KR | 34 | 뽑기·가챠 | - | 2026-10-22 | 2026-10-22 | https://litt.ly/lunapickstudio, https://open.kakao.com/o/socychHi |
| [나너모먼트](https://www.youtube.com/channel/UCal1FeuEWSJcI8-7J5NllKQ) | ID UCal1Feu | KR | 31 | 언박싱·개봉 | 팝마트 | - | 2026-11-09 | - |
| [Caeliria 유나](https://www.youtube.com/channel/UCHjGJxrEW8HryYvrJJRfd-A) | ID UCHjGJxr | KR | 13 | 랜덤박스 | - | 2026-12-16 | 2026-12-16 | - |
| [가십메이커](https://www.youtube.com/channel/UCraALH-UWvYmuxtoxjWkunA) | ID UCraALH- | KR | 8 | 언박싱·개봉 | - | 2026-12-09 | 2026-12-09 | - |

## 3.6 ⑥ 이치방쿠지·가챠·피규어·대리뽑기

**채널 31개** · 국내 18 · 일본 13 · 기타 0 · 라이브 확인 14 · 구독자 중위 4,180


**① 방식** — ㉮ 공식 이치방쿠지(반다이스피리츠) 대행: 매장 재고를 사서 방송에서 대신 뽑아주는 형식, ㉯ LAST ONE(마지막 1개) 프리미엄 경매, ㉰ 가챠·캡슐 대리뽑기, ㉱ 인형뽑기·룰렛·종이뽑기형 대리뽑기(국내 뽑기방).
**② 단가·수익구조** — 공식 정가는 1회 700~990엔(2026년 기준 790~850엔이 다수). 수익은 `대행 수수료 + LAST ONE 프리미엄 + 박스 완판 차익`. 국내 뽑기방은 1회 1,000~5,000원 소액 회전에 배송비를 붙인다.
**③ 타깃** — 애니 팬덤 전반(10~30대). 경품 피규어·머천다이즈의 캐릭터 충성도가 구매를 만든다.
**④ 주의** — 정품 재고 확보 없이 "뽑기만" 돌리면 환불 분쟁이 바로 생긴다. LAST ONE·더블찬스 조건은 원문 고지대로 표시해야 한다. 경품 제공이 결제에 부수하는 형태(구매 특전·콤프)라면 **카드 맞추기(콤프리트)형 특전은 경품류 제공 규정상 금지**이므로 설계 단계에서 걸러야 한다.


| 채널 | 핸들 / 채널ID | 국가 | 구독자 | 유형 | 세부 품목 | 최근 라이브 | 최근 활동 | 판매링크 |
|---|---|---|---:|---|---|---|---|---|
| [おどるヌードル](https://www.youtube.com/channel/UC_u5p5vUcWWeNT2XQByVhkg) | ID UC_u5p5v | JP | 129,000 | 쿠지 | 치이카와·먼작귀, 이치방쿠지 | - | 2026-12-17 | - |
| [ゴールドキーGold Key](https://www.youtube.com/channel/UCHZAl_56UnVcOZFy8dmI86g) | ID UCHZAl_5 | JP | 75,300 | 쿠지 | 이치방쿠지 | 2026-12-17 | 2026-12-17 | - |
| [しらすのちゃんねる🐟](https://www.youtube.com/channel/UCMvTU8EfNomCJ1H1YqOqFpQ) | ID UCMvTU8E | JP | 49,000 | 쿠지 | 치이카와·먼작귀, 이치방쿠지 | - | 2026-12-16 | https://lit.link/shirasunochanneru |
| [즐겜유저성난파도 / Angry waves](https://www.youtube.com/channel/UC2uy9iNZWSYmWx_HWy_evzA) | ID UC2uy9iN | KR | 42,000 | 뽑기·가챠 | 포켓몬 | 2026-12-05 | 2026-12-15 | - |
| [ふぁんVlog](https://www.youtube.com/channel/UCOM7Znl3nL2XCcd3Lp-pLuQ) | ID UCOM7Znl | JP | 38,000 | 쿠지 | 치이카와·먼작귀, 이치방쿠지 | 2026-11-30 | 2026-12-17 | - |
| [돌멩이숲](https://www.youtube.com/channel/UCVnFag8NDwZS8s6KXBxa5Tw) | ID UCVnFag8 | KR | 29,200 | 쿠지 | 주술회전·귀멸·하이큐, 이치방쿠지, 가챠·캡슐 | 2026-11-27 | 2026-12-07 | - |
| [인기유튜버 강하린](https://www.youtube.com/channel/UCkMHxOHvr9CtXb68jfUyJ1Q) | ID UCkMHxOH | KR | 22,200 | 뽑기·가챠 | 산리오, 치이카와·먼작귀, 인형뽑기·룰렛 | - | 2026-12-17 | - |
| [ちゃんしーチャンネル](https://www.youtube.com/channel/UCt6YgeLdDbDF0sPQ1Iuq7GQ) | ID UCt6YgeL | JP | 20,600 | 쿠지 | 치이카와·먼작귀, 이치방쿠지, 가챠·캡슐 | - | 2026-12-16 | - |
| [달제소](https://www.youtube.com/channel/UC2M4Q0-ZH8QMFkcpo5Iqadg) | ID UC2M4Q0- | KR | 19,700 | 쿠지 | 포켓몬, 원피스, 바이스슈발츠, 드래곤볼 | - | 2026-12-12 | - |
| [造形ベッド](https://www.youtube.com/channel/UCxzhQB5qQtiITb-lg2fvH5g) | ID UCxzhQB5 | JP | 11,400 | 쿠지 | 우마무스메, 이치방쿠지 | 2026-12-05 | 2026-12-17 | - |
| [つむぎのフィギュア紹介ch](https://www.youtube.com/channel/UC7m_0WpCmafwB2brVGG9bmw) | ID UC7m_0Wp | JP | 10,700 | 쿠지 | 원피스, 유희왕, 드래곤볼, 주술회전·귀멸·하이큐 | - | 2026-12-17 | - |
| [하쿠](https://www.youtube.com/channel/UCT5TwUitIiHR9_SKbOYAS1w) | ID UCT5TwUi | KR | 9,610 | 쿠지 | 원피스, 치이카와·먼작귀, 주술회전·귀멸·하이큐, 이치방쿠지 | - | 2026-12-09 | - |
| [RYU](https://www.youtube.com/channel/UC4NeJ8qRz3CVZrPQuMdbGgQ) | ID UC4NeJ8q | JP | 5,160 | 쿠지 | 원피스, 드래곤볼, 이치방쿠지 | - | 2026-12-16 | - |
| [こんちきちゃんねる](https://www.youtube.com/channel/UCEHIwr-FpK9uU8Ml_XkQabw) | ID UCEHIwr- | JP | 4,780 | 쿠지 | 드래곤볼, 아크릴·캔뱃지, 이치방쿠지 | - | 2026-12-17 | https://x.com/konchiki_chan |
| [TOBY's Hobby](https://www.youtube.com/channel/UC2CySeRCUfuejIfi5XU4jCg) | ID UC2CySeR | JP | 4,410 | 뽑기·가챠 | 팝마트, 가챠·캡슐, LP·음반 | - | 2026-12-17 | https://x.com/tobyshobby?s=21&t=lSw_Soi1sXIzNzq8EivfRw, https://fansfer.p-dlt.com/MXrkLHt0JgX0gA489fHJSUkRNk32 |
| [ピロモンズ学園🏫一番くじ](https://www.youtube.com/channel/UCw4W4nypbHKrUvSLDYQMicw) | ID UCw4W4ny | JP | 4,180 | 쿠지 | 원피스, F1, 이치방쿠지 | - | 2026-12-12 | - |
| [해부빈 HAVE YOU BEEN](https://www.youtube.com/channel/UCSLqV5bPJWfM8NhpLS3vU4Q) | ID UCSLqV5b | KR | 4,020 | 쿠지 | 원피스, 주술회전·귀멸·하이큐, 이치방쿠지 | - | 2026-12-12 | - |
| [러브비비](https://www.youtube.com/channel/UCNmWtaQPvA8a_7QX_bV6jWA) | ID UCNmWtaQ | KR | 3,490 | 랜덤박스 | 산리오, 가챠·캡슐, 인형뽑기·룰렛 | 2026-12-16 | 2026-12-16 | 카톡·오픈톡 |
| [승수깡](https://www.youtube.com/channel/UCosVKsA784eiU-YdRU_yvvg) | ID UCosVKsA | KR | 3,240 | 뽑기·가챠 | 포켓몬, 치이카와·먼작귀, 주술회전·귀멸·하이큐, 가챠·캡슐 | - | 2026-12-12 | - |
| [100円のウマちゃんねる](https://www.youtube.com/channel/UCiWCNQEMiLGkMskMPZncVsQ) | ID UCiWCNQE | JP | 3,040 | 쿠지 | 홀로라이브, 이치방쿠지, 가챠·캡슐 | - | 2026-12-14 | - |
| [어르티- 히든토이 일산](https://www.youtube.com/channel/UCllVTqqNooqagcKtmO3ol_A) | ID UCllVTqq | KR | 2,960 | 쿠지 | 이치방쿠지, 가챠·캡슐 | 2026-12-17 | 2026-12-17 | - |
| [뽑는데이](https://www.youtube.com/channel/UC0CxoHZgtnZzFynQWv9h1fQ) | ID UC0CxoHZ | KR | 2,240 | 뽑기·가챠 | 치이카와·먼작귀, 인형뽑기·룰렛 | - | 2026-12-13 | - |
| [완전똥손](https://www.youtube.com/channel/UCadBXMqyaJsxaZdmqZKuxqg) | ID UCadBXMq | KR | 2,080 | 뽑기·가챠 | 인형뽑기·룰렛 | 2026-12-15 | 2026-12-15 | https://open.kakao.com/o/gbYC5Uhi |
| [ユキプラch 【ガチャガチャ】](https://www.youtube.com/channel/UCqGldSMo3Na3VLS48deW3Uw) | ID UCqGldSM | JP | 2,050 | 뽑기·가챠 | 가챠·캡슐 | - | 2026-12-17 | https://twitter.com/yukipurach?t=iaY2q26TdyzI2mCnTXDBGw&s=09, https://yukipura.com/ |
| [우기딘이](https://www.youtube.com/channel/UC_9rKzbzZoUFbWHV78qNiEg) | ID UC_9rKzb | KR | 1,540 | 뽑기·가챠 | 인형뽑기·룰렛 | 2026-12-16 | 2026-12-16 | https://open.kakao.com/o/gCVFjKyi, https://band.us/@ukdin1111 |
| [피규어로말해요](https://www.youtube.com/channel/UCddCyvbXZh5yt9CN_2AHx8g) | ID UCddCyvb | KR | 460 | 쿠지 | 원피스, 드래곤볼, 산리오, 치이카와·먼작귀 | 2026-12-14 | 2026-12-14 | - |
| [뽑성](https://www.youtube.com/channel/UCSimlZwfP6nIQap-vdZH_zg) | ID UCSimlZw | KR | 290 | 쿠지 | 산리오, 치이카와·먼작귀, 이치방쿠지, 인형뽑기·룰렛 | 2026-12-15 | 2026-12-15 | https://toon.at/donate/bbobsung, https://open.kakao.com/o/gSEGMDGi |
| [뽑파민](https://www.youtube.com/channel/UCMsluG35sgCcCtsiJLLps6Q) | ID UCMsluG3 | KR | 263 | 쿠지 | 산리오, 이치방쿠지, 인형뽑기·룰렛 | 2026-12-11 | 2026-12-11 | https://toon.at/donate/jeong47905, https://www.instagram.com/jjong6249?igsh=MWltNjJwMTY3ZWkwbg== |
| [쿠지머신 LIVE](https://www.youtube.com/channel/UC-Gwwsm04JUBywHOf4xyzQg) | ID UC-Gwwsm | KR | 177 | 오리파 | 포켓몬, 원피스, 이치방쿠지 | 2026-12-16 | 2026-12-17 | https://kujimachine.com/ |
| [여기저기뿅뿅](https://www.youtube.com/channel/UC_sfDeTjfKgh6PR650wu_TA) | ID UC_sfDeT | KR | 171 | 뽑기·가챠 | 가챠·캡슐 | - | 2026-12-14 | - |
| [윤공](https://www.youtube.com/channel/UCR0pHDvUTrq66txi4CDDtdQ) | ID UCR0pHDv | KR | 130 | 쿠지 | 디지몬, 주술회전·귀멸·하이큐, 이치방쿠지 | 2026-08-26 | 2026-09-08 | - |

## 3.7 ⑦ K-POP 앨범·포토카드·시즌그리팅

**채널 10개** · 국내 6 · 일본 2 · 기타 2 · 라이브 확인 1 · 구독자 중위 10,910


**① 방식** — 앨범깡(앨범 여러 장 개봉), 포카깡(포토카드 랜덤 개봉), 시즌그리팅·응원봉 언박싱, 분철(멤버별 분배) 라이브, 랜덤박스 판매.
**② 단가·수익구조** — 앨범 정가 20,000~25,000원대, 포토카드 건당 평균 거래액 42,000원(2026 상반기 번개장터). 2026년 1~11월 K-POP 피지컬 앨범 판매는 약 1억 160만 장, 수출 4억 670만 달러(+67.8%). 수익은 `앨범 벌크 매입 할인 + 포카 분철·양도 차익`. 소비자원 조사에서 앨범 구매자의 48%가 굿즈 때문에 샀고, 원하는 멤버 카드 1장을 얻는 데 평균 5장(약 12만 2,000원)을 쓴다 — 반복 구매가 구조적으로 발생한다.
**③ 타깃** — 10~20대 여성 팬덤이 중심. 해외 팬덤(동남아·일본·북미) 비중이 커지며 포카 거래가 국경을 넘는다.
**④ 주의** — ⑴ 포토카드는 앨범에 무작위 동봉되는 "상품"이라 경품류 규제 대상은 아니지만, 확률 미공개·밀어내기식 구성은 소비자원·국회에서 계속 문제로 지적된다(응답자 80.4%가 확률 공개 요구). ⑵ 미공개 포카·특전 카드의 재판매는 기획사 약관과 충돌할 수 있다. ⑶ 실측상 국내 앨범깡 채널 대부분이 개인 팬 계정(구독 수십~수백 명)이고, 상업 대리깡 채널은 소수다.


| 채널 | 핸들 / 채널ID | 국가 | 구독자 | 유형 | 세부 품목 | 최근 라이브 | 최근 활동 | 판매링크 |
|---|---|---|---:|---|---|---|---|---|
| [otaku no arin / おたくのありん ](https://www.youtube.com/channel/UCDldk6teTTLmakCheBMolIw) | ID UCDldk6t | JP | 52,900 | 쿠지 | 포켓몬, 팝마트, K-POP 앨범·포카, 이치방쿠지 | - | 2026-12-16 | - |
| [미루](https://www.youtube.com/channel/UC1_UaamC5LFTSBi-OKcr-CA) | ID UC1_Uaam | KR | 35,900 | 언박싱·개봉 | K-POP 앨범·포카 | - | 2026-11-15 | - |
| [K-pop Unboxed](https://www.youtube.com/channel/UCtNJwEL1A7oaXlNa4VqYIGA) | ID UCtNJwEL | US | 33,800 | 브레이크 | K-POP 앨범·포카 | - | 2026-12-16 | - |
| [mokaunboxings](https://www.youtube.com/channel/UCvbxBa4p7fUH69qnpjWJgVQ) | ID UCvbxBa4 | 미표기 | 24,800 | 언박싱·개봉 | K-POP 앨범·포카 | - | 2026-12-16 | - |
| [REA](https://www.youtube.com/channel/UCExWF19a72mRvVXef0Azwyg) | ID UCExWF19 | KR | 15,500 | 랜덤박스 | K-POP 앨범·포카, LP·음반 | 2026-10-30 | 2026-12-09 | - |
| [나꾸 nakku](https://www.youtube.com/channel/UCKFQ1jsPO5m_rTgtMXz-9gg) | ID UCKFQ1js | KR | 6,320 | 브레이크 | K-POP 앨범·포카 | - | 2026-12-09 | - |
| [FOCUS ONBOXING](https://www.youtube.com/channel/UC8RBdINJUQFwlUYJKCFByHQ) | ID UC8RBdIN | KR | 2,410 | 언박싱·개봉 | K-POP 앨범·포카 | - | 2026-12-17 | - |
| [쮸리](https://www.youtube.com/channel/UC4d11GQNPZ-y8cwybsZVbag) | ID UC4d11GQ | KR | 532 | 뽑기·가챠 | K-POP 앨범·포카 | - | 2026-12-13 | - |
| [보보](https://www.youtube.com/channel/UCIjKMPGywy9ZPc22ONx2mNg) | ID UCIjKMPG | JP | 474 | 언박싱·개봉 | - | - | 2026-12-15 | - |
| [워니](https://www.youtube.com/channel/UCnSF8HAlpZX0qZ32jyr25nQ) | ID UCnSF8HA | KR | 88 | 언박싱·개봉 | K-POP 앨범·포카, LP·음반 | - | 2026-10-13 | - |

## 3.8 ⑧ 애니·캐릭터 굿즈깡 (치이카와·산리오·아크릴·캔뱃지)

**채널 28개** · 국내 28 · 일본 0 · 기타 0 · 라이브 확인 8 · 구독자 중위 240


**① 방식** — 캐릭터 랜덤굿즈깡: 아크릴 스탠드·캔뱃지·파샤코레(ぱしゃこれ)·랜덤 피규어·랜덤 스쿱(소품 랜덤 담기). 라이브에서 봉투·박스를 열어 당첨 캐릭터를 확인하고, 채팅으로 교환·양도를 중개한다.
**② 단가·수익구조** — 1회 1,000~9,000원(가챠·랜덤뽑기), 박스 단위 15,000~30,000원. 수익은 소액 다품목 회전 + 인기 캐릭터 프리미엄. 객단가는 낮지만 재구매율이 높다.
**③ 타깃** — 10~20대 여성, 캐릭터 덕질층. 치이카와·산리오·주술회전·귀멸·하이큐가 축.
**④ 주의** — ⑴ 일본 정품·국내 정품·중국 병행 구분(가품 다수). ⑵ 캐릭터 라이선스 없는 자작 굿즈 판매는 상표·저작권 침해. ⑶ 소액 결제가 잦아 미성년자 결제 취소·환불 분쟁이 생기기 쉽다.


| 채널 | 핸들 / 채널ID | 국가 | 구독자 | 유형 | 세부 품목 | 최근 라이브 | 최근 활동 | 판매링크 |
|---|---|---|---:|---|---|---|---|---|
| [다꾸녀신](https://www.youtube.com/channel/UCXCnVqXltSsMD9L6geS-T7A) | ID UCXCnVqX | KR | 301,000 | 랜덤박스 | 산리오, 레고·미니피규어 | - | 2026-12-17 | - |
| [파피 P a P i](https://www.youtube.com/channel/UCGW1-w0m0Q-9kb6bMX2lwKQ) | ID UCGW1-w0 | KR | 2,990 | 뽑기·가챠 | 팝마트, 산리오, 치이카와·먼작귀, 주술회전·귀멸·하이큐 | - | 2026-12-17 | - |
| [모숍 모모](https://www.youtube.com/channel/UCtNMsTEBP0qT5sgtvJ1f2fQ) | ID UCtNMsTE | KR | 1,330 | 쿠지 | 노미·베이비쓰리, 산리오, 이치방쿠지, 가챠·캡슐 | 2026-09-30 | 2026-09-30 | - |
| [큐트모먼트 cute moment store](https://www.youtube.com/channel/UCTcbu6VTvTz4XBH_v3hPVHQ) | ID UCTcbu6V | KR | 1,240 | 뽑기·가챠 | 산리오, 치이카와·먼작귀 | - | 2026-11-24 | - |
| [뿜박스《뿌미랜드》](https://www.youtube.com/channel/UCV39Nc7NpSIxono6zYUSpUw) | ID UCV39Nc7 | KR | 1,170 | 랜덤박스 | 산리오 | 2026-12-17 | 2026-12-17 | - |
| [도도래빗 문구상점](https://www.youtube.com/channel/UCNcTDV-OsiXpapkkq_nCY5w) | ID UCNcTDV- | KR | 1,080 | 랜덤박스 | 산리오 | - | 2026-10-22 | - |
| [하루쿠지](https://www.youtube.com/channel/UChP4oCC_xMOAR_qSsTTi9NQ) | ID UChP4oCC | KR | 1,050 | 쿠지 | 산리오, 치이카와·먼작귀, 이치방쿠지, 가챠·캡슐 | 2026-12-17 | 2026-12-17 | - |
| [굳굿깔까](https://www.youtube.com/channel/UCtWkI_PxgFuhQqpubd9yFWQ) | ID UCtWkI_P | KR | 627 | 뽑기·가챠 | 치이카와·먼작귀, 주술회전·귀멸·하이큐, 아크릴·캔뱃지, 가챠·캡슐 | - | 2026-12-17 | - |
| [무드스쿱](https://www.youtube.com/channel/UCwMyfAujiNQvOFk6gaZrYdg) | ID UCwMyfAu | KR | 599 | 뽑기·가챠 | 산리오 | - | 2026-10-29 | - |
| [예꾀 b](https://www.youtube.com/channel/UCoD-cY0ZWtCmKbkmmhZ-Ruw) | ID UCoD-cY0 | KR | 533 | 쿠지 | 치이카와·먼작귀, 이치방쿠지, 가챠·캡슐 | - | 2026-12-16 | - |
| [뚜미쭈니](https://www.youtube.com/channel/UC9bMsRKaWt2gBuz8wV6iUzw) | ID UC9bMsRK | KR | 513 | 뽑기·가챠 | 주술회전·귀멸·하이큐, 가챠·캡슐 | - | 2026-12-17 | - |
| [떠에](https://www.youtube.com/channel/UCe5RWoWsy-5nTHsBdNSo8vw) | ID UCe5RWoW | KR | 359 | 뽑기·가챠 | 치이카와·먼작귀 | - | 2026-12-10 | - |
| [캡슐팝](https://www.youtube.com/channel/UCPfAWtnHueEXuMsorRx5mcg) | ID UCPfAWtn | KR | 297 | 뽑기·가챠 | 산리오, 치이카와·먼작귀, 가챠·캡슐 | 2026-12-17 | 2026-12-17 | http://pf.kakao.com/_HJSeX |
| [헬로코코 소품샵](https://www.youtube.com/channel/UCGzanceRNyRwa0JDMyDWbGA) | ID UCGzance | KR | 269 | 뽑기·가챠 | 산리오 | - | 2026-12-16 | - |
| [리하몽몽](https://www.youtube.com/channel/UCtsaNsDB4L8hZaNJwTjEc9w) | ID UCtsaNsD | KR | 212 | 랜덤박스 | 치이카와·먼작귀, K-POP 앨범·포카 | - | 2026-12-07 | - |
| [한꼬뿌찌끄뤼](https://www.youtube.com/channel/UC3-ng14l7qFqy817gHUw7vQ) | ID UC3-ng14 | KR | 179 | 뽑기·가챠 | 산리오 | 2026-12-17 | 2026-12-17 | - |
| [오묘_zip](https://www.youtube.com/channel/UCbJprbd-oO_ckAWMXGGaqWg) | ID UCbJprbd | KR | 152 | 뽑기·가챠 | 노미·베이비쓰리, 산리오, 치이카와·먼작귀, 가챠·캡슐 | - | 2026-12-16 | - |
| [삐뽀네](https://www.youtube.com/channel/UC66UsWLny4KqVnnODY7lzSw) | ID UC66UsWL | KR | 147 | 뽑기·가챠 | 산리오, 가챠·캡슐 | 2026-12-17 | 2026-12-17 | - |
| [피규어좋아해](https://www.youtube.com/channel/UC0GFKlH2snl6OV9r6MIoMJg) | ID UC0GFKlH | KR | 87 | 뽑기·가챠 | 주술회전·귀멸·하이큐, 가챠·캡슐 | - | 2026-12-11 | - |
| [뿜박스《뿌미랜드》](https://www.youtube.com/channel/UCp6n26frhaDXdl95oE_CrFg) | ID UCp6n26f | KR | 63 | 랜덤박스 | 산리오 | 2026-12-04 | 2026-12-04 | - |
| [라니글로리](https://www.youtube.com/channel/UC2s7NvVYWSzbUz_TcTlAImA) | ID UC2s7NvV | KR | 60 | 랜덤박스 | 산리오 | - | 2026-12-17 | - |
| [몽그리상점(MONGLE)  l 랜덤스쿱  l 랜덤박스](https://www.youtube.com/channel/UCC_WPliI29IkYCS9jHU-hrw) | ID UCC_WPli | KR | 41 | 랜덤박스 | 산리오 | - | 2026-10-27 | - |
| [도파민세카이](https://www.youtube.com/channel/UCgkkCujB8D3LIWzBs-Fpy1Q) | ID UCgkkCuj | KR | 31 | 뽑기·가챠 | 산리오, 치이카와·먼작귀, 아크릴·캔뱃지, 건프라·프라모델 | - | 2026-12-13 | - |
| [나는이루리](https://www.youtube.com/channel/UCiwHCjtuW7nweBoDgJkp6Bg) | ID UCiwHCjt | KR | 29 | 뽑기·가챠 | 포켓몬, 주술회전·귀멸·하이큐, 가챠·캡슐, 인형뽑기·룰렛 | - | 2026-11-19 | - |
| [이치고 밀크](https://www.youtube.com/channel/UCn3zUSlsUm01zPs8mJ3WwJQ) | ID UCn3zUSl | KR | 10 | 랜덤박스 | 산리오, 치이카와·먼작귀 | - | 2026-12-14 | - |
| [스태리STARRY](https://www.youtube.com/channel/UC8mvzqDo2MKqoLX5UCakU2A) | ID UC8mvzqD | KR | 3 | 랜덤박스 | 산리오 | 2026-12-06 | 2026-12-06 | - |
| [뽀모픽(PPOMO PICK)](https://www.youtube.com/channel/UCW6OtUtFcCi0EMcl6zIoBaA) | ID UCW6OtUt | KR | 3 | 쿠지 | 산리오, 치이카와·먼작귀, 이치방쿠지, 인형뽑기·룰렛 | - | 2026-12-14 | - |
| [붕어공듀](https://www.youtube.com/channel/UCo8t8i7UlukjRDQnbmm4Cow) | ID UCo8t8i7 | KR | 2 | 랜덤박스 | 치이카와·먼작귀 | - | 2026-12-15 | - |

## 3.9 ⑨ 레고·브릭·건프라·프라모델 럭키박스

**채널 3개** · 국내 1 · 일본 0 · 기타 2 · 라이브 확인 0 · 구독자 중위 105,000


**① 방식** — 레고 미니피규어 시리즈(시즌별 12종) 랜덤 개봉, 레고 럭키박스(중고 브릭·미니피그 랜덤 구성), 건프라·프라모델 럭키박스(박스 단위 랜덤 발송). 실측으로는 **라이브 판매 채널이 사실상 확인되지 않았다** — 검색 93회 중 '레고 랜덤박스' 관련 영상 25건은 개봉 쇼츠·리뷰가 대부분이고, 라이브 판매는 스마트스토어·카톡으로 이뤄진다.
**② 단가·수익구조** — 레고 미니피규어 1개 5,000~6,000원대, 럭키박스 3만~10만원 구성. 중고 브릭 매입→랜덤 구성 판매가 마진의 원천이지만, 구성품 가치 편차가 커서 "복불복" 불만이 잦다.
**③ 타깃** — 30~40대 성인 취미층(키덜트) + 자녀 동반 구매.
**④ 주의** — 중고·개봉품을 신품처럼 표시하면 기만 표시. 레고는 상표권이 엄격해 "레고 호환" 표기 없이 레고 명칭을 쓰면 문제가 된다. 프라모델 럭키박스는 재판·한정판 여부를 오표기하기 쉽다.


| 채널 | 핸들 / 채널ID | 국가 | 구독자 | 유형 | 세부 품목 | 최근 라이브 | 최근 활동 | 판매링크 |
|---|---|---|---:|---|---|---|---|---|
| [Dos Bros Toys](https://www.youtube.com/channel/UCGL5LjPtGJ6u_54pskT2CBg) | ID UCGL5LjP | 미표기 | 232,000 | 언박싱·개봉 | 포켓몬 | - | 2026-11-25 | - |
| [FloridaStuds](https://www.youtube.com/channel/UCddX47UuPAUCceiBVD5WsGw) | ID UCddX47U | 미표기 | 105,000 | 언박싱·개봉 | 레고·미니피규어 | - | 2026-12-16 | https://www.brickify.com/ |
| [놀자](https://www.youtube.com/channel/UCx1CTB3x1rGILi-44Br01JQ) | ID UCx1CTB3 | KR | 56 | 언박싱·개봉 | 포켓몬, 원피스, 야구, 축구 | - | 2026-12-12 | - |

## 3.10 ⑩ 해외 이색 스쿱·자연물 (진주 조개·원석·지오드)

**채널 21개** · 국내 6 · 일본 1 · 기타 14 · 라이브 확인 6 · 구독자 중위 845


**① 방식** — ㉮ 진주 조개 까기(Pearl Party): 조개를 라이브에서 까서 진주 등급을 확인, ㉯ 원석·크리스탈 스쿱: 자갈·원석 더미에서 스쿱으로 담아 판매, ㉰ 지오드·화석 깨기, ㉱ 뷰티·악세서리 랜덤 스쿱(국내 소품샵형).
**② 단가·수익구조** — 진주 조개·지오드는 개당 단위(달러 결제)로 소액 판매하고, 국내 랜덤스쿱형은 39,900원·79,900원·119,700원처럼 구성 금액을 정해 담아주는 방식이 확인된다(캐릭터 굿즈 스쿱 포함). 수익은 벌크 매입 단가 대비 구성 판매가. 등급이 붙는 진주는 고등급 1개로 원가를 회수하는 구조라 "대박 1개" 연출이 판매를 만든다.
**③ 타깃** — 해외 여성 30~50대(주얼리 DIY·힐링 콘텐츠), 국내는 소품·악세서리 랜덤스쿱을 찾는 10~20대 여성.
**④ 주의** — 진주·원석의 등급·산지 표시를 과장하면 표시광고 위반. 해외 채널은 국가별 광물 수입 규제·CITES(멸종위기종) 해당 품목 주의. 국내는 악세서리 소재(니켈 등) 알레르기 고지가 필요하다.


| 채널 | 핸들 / 채널ID | 국가 | 구독자 | 유형 | 세부 품목 | 최근 라이브 | 최근 활동 | 판매링크 |
|---|---|---|---:|---|---|---|---|---|
| [Kamoka Pearl](https://www.youtube.com/channel/UCgHm3qONU9Q7fe4QmJB8m7g) | ID UCgHm3qO | US | 1,890,000 | 언박싱·개봉 | 진주·조개 | - | 2026-12-11 | - |
| [New9 Crystals](https://www.youtube.com/channel/UCsH73W-21O2ReaJsBoYxDYw) | ID UCsH73W- | 미표기 | 1,630,000 | 언박싱·개봉 | 원석·크리스탈 | - | 2026-12-17 | - |
| [Lucky star store ](https://www.youtube.com/channel/UC0mPdf5owqffHv8S3Eqsm1A) | ID UC0mPdf5 | 미표기 | 598,000 | 랜덤박스 | - | - | 2026-12-17 | - |
| [Pearl Girl](https://www.youtube.com/channel/UCFruKhxhHaAd4EWjavRuKOA) | ID UCFruKhx | IT | 354,000 | 언박싱·개봉 | 축구, 진주·조개, 향수·뷰티 | - | 2026-12-17 | - |
| [The Pearl Dude](https://www.youtube.com/channel/UCrFposgFc9EhRVuMRENGnPQ) | ID UCrFposg | US | 132,000 | 언박싱·개봉 | 진주·조개 | - | 2026-12-16 | - |
| [Richmond Vision](https://www.youtube.com/channel/UCnu1GImbwww9JIi_MLOPDuQ) | ID UCnu1GIm | US | 35,000 | 언박싱·개봉 | 축구, 진주·조개 | - | 2026-11-19 | - |
| [Jekira Crystal Bracelet](https://www.youtube.com/channel/UCAXDifH2bT-J2nO9_2mlUBw) | ID UCAXDifH | US | 22,300 | 랜덤박스 | 원석·크리스탈, 향수·뷰티 | - | 2026-12-17 | - |
| [Jekira Crystal Jewelry](https://www.youtube.com/channel/UCx-4Z5Iuqhji9SniMnRPyNg) | ID UCx-4Z5I | GB | 11,800 | 랜덤박스 | 원석·크리스탈, 향수·뷰티 | - | 2026-12-17 | https://www.jekira.com |
| [The Joyful Pearl (Wendy)](https://www.youtube.com/channel/UCuPAxkYgqEgYS582gU6ZgjQ) | ID UCuPAxkY | US | 5,180 | 언박싱·개봉 | 진주·조개, LP·음반 | 2026-02-16 | 2026-09-12 | - |
| [Chris](https://www.youtube.com/channel/UCQickVCB8w2to0vZL46tjYQ) | ID UCQickVC | US | 3,420 | 언박싱·개봉 | 진주·조개 | 2026-12-17 | 2026-12-17 | - |
| [빛고운돌](https://www.youtube.com/channel/UCLpifDFSN0Zxwgns8BkTgIw) | ID UCLpifDF | KR | 845 | 언박싱·개봉 | 진주·조개, 원석·크리스탈 | - | 2026-12-15 | 카톡·오픈톡 |
| [Stephanie | Prism & Pebble Crystal Shop](https://www.youtube.com/channel/UCW1BEsdRQj--12RqE9gflzQ) | ID UCW1BEsd | US | 710 | 언박싱·개봉 | 원석·크리스탈, LP·음반, 향수·뷰티 | - | 2026-12-16 | - |
| [백작부인 보물창고](https://www.youtube.com/channel/UCV_BXbaZsNSQkCIbRryk6ww) | ID UCV_BXba | KR | 625 | 뽑기·가챠 | - | 2026-12-12 | 2026-12-16 | - |
| [Clearwatercrystalco](https://www.youtube.com/channel/UCQZ9fvOcqYsl2INin6J2kWw) | ID UCQZ9fvO | 미표기 | 485 | 랜덤박스 | 원석·크리스탈 | - | 2026-11-07 | - |
| [위시스톤](https://www.youtube.com/channel/UCGioXBlYHgzfbJYSf4WV2aQ) | ID UCGioXBl | KR | 249 | 언박싱·개봉 | 원석·크리스탈 | - | 2026-12-10 | https://linktr.ee/87452 |
| [몽글스쿱](https://www.youtube.com/channel/UCJvdxX1d2NvcVXm3yUN-X2w) | ID UCJvdxX1 | KR | 149 | 뽑기·가챠 | - | 2026-11-06 | 2026-11-06 | https://smartstore.naver.com/monglescoop |
| [윤이네잡화점](https://www.youtube.com/channel/UCWCCnMKAAYJlV7xgkZU8xzg) | ID UCWCCnMK | KR | 116 | 언박싱·개봉 | 가챠·캡슐 | 2026-12-07 | 2026-12-15 | - |
| [ヲタネキのゆるっとユートピア探訪](https://www.youtube.com/channel/UCGpSr_bG0Q6CCDiolZ3psWA) | ID UCGpSr_b | JP | 110 | 뽑기·가챠 | 우마무스메, 치이카와·먼작귀, 진주·조개, 가챠·캡슐 | - | 2026-12-11 | - |
| [kcpearls_creates](https://www.youtube.com/channel/UCW1WES_S42N2Aopc-4qc1tA) | ID UCW1WES_ | 미표기 | 19 | 언박싱·개봉 | 축구, 진주·조개, 원석·크리스탈 | - | 2026-10-06 | - |
| [Flora Crystal Gift 🎁 ](https://www.youtube.com/channel/UCPEJgPYzjpDBxiLl8nTTCzg) | ID UCPEJgPY | 미표기 | 13 | 언박싱·개봉 | 원석·크리스탈 | - | 2026-12-16 | - |
| [츄츄마켓](https://www.youtube.com/channel/UC0PkcNyMrnlKwGh3LprkymA) | ID UC0PkcNy | KR | 2 | 랜덤박스 | - | 2026-07-10 | 2026-08-17 | - |

## 3.11 ⑪ 뷰티·향수·문구 미스터리 스쿱

**채널 7개** · 국내 3 · 일본 0 · 기타 4 · 라이브 확인 1 · 구독자 중위 1,480


**① 방식** — 문구·다꾸 소품 랜덤 포장(포용계), 향수·화장품 미스터리 박스, 소품샵 랜덤 스쿱. 라이브에서 주문자별 랜덤 구성을 포장하며 보여준다.
**② 단가·수익구조** — 1회 500~10,000원대 소액 상품이 중심이고, 박스형은 3만~10만원. 수익은 소품 벌크 매입 마진 + 포장·구성 서비스 가치.
**③ 타깃** — 10~20대 여성, 다꾸·포장 콘텐츠 소비층.
**④ 주의** — 화장품은 **화장품법상 표시·광고 규제와 한글 표시 의무**가 있고, 향수는 알코올·항공 운송 제한이 있다. 해외 직구 제품을 랜덤 구성에 넣으면 한글 표시사항이 없어 문제가 된다. 주류·담배를 구성품으로 넣는 것은 온라인 판매 자체가 제한돼 사실상 불가능하다(실측 중 '52,000원 술 랜덤박스' 사례는 콘텐츠형).


| 채널 | 핸들 / 채널ID | 국가 | 구독자 | 유형 | 세부 품목 | 최근 라이브 | 최근 활동 | 판매링크 |
|---|---|---|---:|---|---|---|---|---|
| [Jon Cit Unbox](https://www.youtube.com/channel/UCY6OTcvhI8kLL-q_VrDyYqA) | ID UCY6OTcv | 미표기 | 42,800 | 언박싱·개봉 | - | - | 2026-12-17 | - |
| [포엠문구](https://www.youtube.com/channel/UCvBQlWExHQwniDEN5giGE7Q) | ID UCvBQlWE | KR | 9,380 | 랜덤박스 | - | - | 2026-11-29 | - |
| [ProfessorJosh](https://www.youtube.com/channel/UCmNb5h7jV_i1-IVQZbXWWUA) | ID UCmNb5h7 | US | 8,770 | 랜덤박스 | - | 2026-12-04 | 2026-12-16 | - |
| [나니문구점](https://www.youtube.com/channel/UCTRj7kZGuyxYwa-l30MDywQ) | ID UCTRj7kZ | KR | 1,480 | 뽑기·가챠 | - | - | 2026-12-16 | - |
| [Less Talking More Shopping25](https://www.youtube.com/channel/UCz3bWQFdBpkDOYsPWGsdtzw) | ID UCz3bWQF | US | 907 | 랜덤박스 | - | - | 2026-12-16 | https://www.ebay.com/usr/lesstalkingmoreshopping25, https://www.instagram.com/lesstalkingmoreshopping25?igsh=c3kyZDQzMnllZTZm&utm_source=qr |
| [Anne Marino](https://www.youtube.com/channel/UCUoNHlPRi79sr3PBfVT-BDw) | ID UCUoNHlP | US | 505 | 언박싱·개봉 | 향수·뷰티 | - | 2026-12-17 | - |
| [베베](https://www.youtube.com/channel/UC9VcSh84kbFRDFbq1AcgE-Q) | ID UC9VcSh8 | KR | 483 | 랜덤박스 | - | - | 2026-12-16 | - |

## 3.12 ⑫ 레트로 게임·콘솔·LP/음반·반품 팔레트 미스터리박스

**채널 8개** · 국내 0 · 일본 0 · 기타 8 · 라이브 확인 7 · 구독자 중위 38,250


**① 방식** — LP·음반 랜덤박스, 레트로 게임팩·콘솔 묶음, 반품 팔레트(Amazon returns) 언박싱, 게임·굿즈 미스터리박스. 해외가 주무대이며 라이브로 팔레트를 열어 물건을 경매한다.
**② 단가·수익구조** — 팔레트·재고 묶음을 매입해 라이브 경매로 개별 판매한다. LP 랜덤박스는 장당 소액 구성. 수익은 "팔레트 총매입가 < 라이브 총낙찰가"의 차익, 즉 재고 처리 능력이 마진을 만든다.
**③ 타깃** — 해외 남성 30~50대 수집가·리셀러, 국내는 LP·레트로 게임 소수 마니아.
**④ 주의** — 반품 팔레트는 개인정보(송장·라벨) 노출 위험이 있고, 파손·결함 상품을 정상품처럼 팔면 표시광고 위반. 게임 소프트웨어·콘솔은 지역코드·계정 귀속 문제, 음반은 저작권(불법 복제) 주의.


| 채널 | 핸들 / 채널ID | 국가 | 구독자 | 유형 | 세부 품목 | 최근 라이브 | 최근 활동 | 판매링크 |
|---|---|---|---:|---|---|---|---|---|
| [Joys Noise](https://www.youtube.com/channel/UCr23KfvAGlI9mGrmZyPBozQ) | ID UCr23Kfv | US | 257,000 | 랜덤박스 | LP·음반 | 2026-12-15 | 2026-12-17 | - |
| [UNBOX IT](https://www.youtube.com/channel/UChA6IdL9BTnNx7RbqZlg8Gg) | ID UChA6IdL | AU | 230,000 | 랜덤박스 | 팝마트, 레트로 게임·콘솔 | 2026-12-17 | 2026-12-17 | - |
| [Hooked on Pickin'](https://www.youtube.com/channel/UCycgMFO8Toq4Lhteg2-nRdw) | ID UCycgMFO | US | 115,000 | 언박싱·개봉 | 진주·조개, 레트로 게임·콘솔 | 2026-12-16 | 2026-12-16 | https://www.hookedonpickin.com/, https://hookedonpickin.hibid.com/ |
| [The Family Flips](https://www.youtube.com/channel/UCjvKoNaWxOwhAHpC1tw-Odg) | ID UCjvKoNa | US | 58,400 | 언박싱·개봉 | LP·음반, 레트로 게임·콘솔 | 2026-12-11 | 2026-12-17 | - |
| [Rynsey Unboxed](https://www.youtube.com/channel/UCN7gLUlrMkJOI1vg4fGY1-w) | ID UCN7gLUl | US | 18,100 | 언박싱·개봉 | LP·음반 | - | 2026-12-17 | - |
| [Retail Regulators](https://www.youtube.com/channel/UCDIXAA-_-d7PGgA11oz6NdQ) | ID UCDIXAA- | US | 4,650 | 랜덤박스 | 레트로 게임·콘솔 | 2026-12-13 | 2026-12-17 | - |
| [Home-Fi](https://www.youtube.com/channel/UCmd45H5wLEi5I0L5GywdqyQ) | ID UCmd45H5 | US | 318 | 랜덤박스 | 미식축구, 레트로 게임·콘솔 | 2026-12-15 | 2026-12-15 | - |
| [AMAZE DEALS](https://www.youtube.com/channel/UCKVSPZ8B0IaxRgDW5083snw) | ID UCKVSPZ8 | 미표기 | 15 | 랜덤박스 | 레트로 게임·콘솔 | 2026-12-11 | 2026-12-11 | - |

## 3.13 ⑬ 국내 이색 뽑기 (인형뽑기·룰렛·종이뽑기·천원의 행복)

**채널 11개** · 국내 11 · 일본 0 · 기타 0 · 라이브 확인 9 · 구독자 중위 231


**① 방식** — 인형뽑기 대리(집게 조작), 룰렛·사다리·종이뽑기, 캡슐뽑기, "천원의 행복"형 저가 뽑기. 시청자가 채팅으로 신청하고 진행자가 대신 뽑아 배송한다.
**② 단가·수익구조** — 1회 1,000~5,000원(실측 "천원의 행복"·캡슐뽑기 구성), 배송비 별도. 수익은 `뽑기 판매액 + 배송비 마진 − 상품 원가`. 상품 원가를 낮게 잡고 회전을 높이는 구조라 객단가보다 방송 길이가 수익을 결정한다.
**③ 타깃** — 10~30대, 도파민·구경형 시청자. 남녀 비율이 타 장르보다 고르다.
**④ 주의** — 룰렛·사다리형은 "꽝"이 있으면 경품류 제공 규정(일반 현상·최고액 10만원·총액 2% 한도, 카드 맞추기형 금지)와 충돌할 수 있어 상품 구성표를 공개해야 한다. 상품가치가 낮은데 고가 상품을 미끼로 쓰면 기만 표시. 배송 지연·미배송 분쟁이 가장 흔하다.


| 채널 | 핸들 / 채널ID | 국가 | 구독자 | 유형 | 세부 품목 | 최근 라이브 | 최근 활동 | 판매링크 |
|---|---|---|---:|---|---|---|---|---|
| [헬키헌터](https://www.youtube.com/channel/UCmU84tO39BPwxPH9ic0u-4Q) | ID UCmU84tO | KR | 2,690 | 뽑기·가챠 | 치이카와·먼작귀, 인형뽑기·룰렛 | 2026-12-15 | 2026-12-15 | - |
| [베베별](https://www.youtube.com/channel/UC7GdlP4kIyoM6bHZWyulv4A) | ID UC7GdlP4 | KR | 1,160 | 뽑기·가챠 | 노미·베이비쓰리, 산리오, 인형뽑기·룰렛 | 2026-12-03 | 2026-12-03 | - |
| [두두언니](https://www.youtube.com/channel/UC-PkEOa6x8g4ygO3skYclaQ) | ID UC-PkEOa | KR | 950 | 뽑기·가챠 | 노미·베이비쓰리, 산리오, 치이카와·먼작귀, 가챠·캡슐 | 2026-12-17 | 2026-12-17 | 카톡·오픈톡 |
| [엄지뽑기방](https://www.youtube.com/channel/UClI-x0kYNOPQy6dK-Iyvyxw) | ID UClI-x0k | KR | 545 | 뽑기·가챠 | 노미·베이비쓰리, 산리오, 치이카와·먼작귀, 가챠·캡슐 | 2026-12-17 | 2026-12-17 | - |
| [화다닥야홍](https://www.youtube.com/channel/UCeudcMg5CFmiBrlmi8PgdLw) | ID UCeudcMg | KR | 491 | 뽑기·가챠 | 포켓몬, 산리오, 치이카와·먼작귀, 인형뽑기·룰렛 | 2026-12-17 | 2026-12-17 | https://open.kakao.com/o/gg69ynYi |
| [포키오픈](https://www.youtube.com/channel/UCgKI4W_YCFgDc8h-hLXPvSw) | ID UCgKI4W_ | KR | 231 | 랜덤박스 | 스니커즈·패션 | 2026-12-17 | 2026-12-17 | - |
| [뽑고놀고](https://www.youtube.com/channel/UCQIroT1TocFpr4B9OK-uU8Q) | ID UCQIroT1 | KR | 227 | 뽑기·가챠 | 산리오, 가챠·캡슐 | 2026-12-16 | 2026-12-16 | https://open.kakao.com/o/pGl2MxUi |
| [집게로그](https://www.youtube.com/channel/UC_5knDT3UmxKkM0gmpwEUdw) | ID UC_5knDT | KR | 166 | 뽑기·가챠 | 산리오, 인형뽑기·룰렛 | - | 2026-12-16 | - |
| [고라파덕](https://www.youtube.com/channel/UCAP7H0URQFomYi7U0USzkKg) | ID UCAP7H0U | KR | 128 | 뽑기·가챠 | 인형뽑기·룰렛 | 2026-12-05 | 2026-12-05 | - |
| [뽑나비](https://www.youtube.com/channel/UCDEqX-0raBKTaC58gqbTKXg) | ID UCDEqX-0 | KR | 124 | 뽑기·가챠 | 가챠·캡슐, 인형뽑기·룰렛 | 2026-12-14 | 2026-12-14 | - |
| [HappyVirus](https://www.youtube.com/channel/UCb-KUitA-zR1aDl31mHEWbQ) | ID UCb-KUit | KR | 26 | 뽑기·가챠 | 인형뽑기·룰렛 | - | 2026-12-06 | - |

## 3.14 ⑭ 패션·스니커즈 정품 럭키백/미스터리박스

**채널 1개** · 국내 1 · 일본 0 · 기타 0 · 라이브 확인 0 · 구독자 중위 1,040


**① 방식** — 정품 브랜드 럭키백(이월 재고 랜덤 구성), 스니커즈 미스터리박스, 편집샵 럭키백. 라이브에서는 구성품을 열어 보여주는 형태가 일반적.
**② 단가·수익구조** — 실측 제목에서 9,900원·74,900원대 럭키박스가 확인된다. 수익은 이월·시즌오프 재고의 번들 마진. 반품·재고 처리 목적이 커서 마진보다 회전이 목적이다.
**③ 타깃** — 20~40대 여성(브랜드 럭키백), 20~30대 남성(스니커즈).
**④ 주의** — **레플리카·짝퉁 절대 금지**(상표법). 정품 감정서·구매처 증빙이 없으면 취급하지 않는 게 안전하다. 사이즈·색상 교환 불가 조건은 청약철회 제한 고지 요건을 갖춰야 한다.


| 채널 | 핸들 / 채널ID | 국가 | 구독자 | 유형 | 세부 품목 | 최근 라이브 | 최근 활동 | 판매링크 |
|---|---|---|---:|---|---|---|---|---|
| [득선남2](https://www.youtube.com/channel/UCRMZDu1_wOJcmfhfATHeeTQ) | ID UCRMZDu1 | KR | 1,040 | 랜덤박스 | 농구, 축구, 향수·뷰티, 스니커즈·패션 | - | 2026-12-14 | - |


## 4. 법적·플랫폼 경계 총정리 (장르 공통)

| 쟁점 | 확인된 사실 | 출처 |
|---|---|---|
| 랜덤박스 판매 자체 | 불법이 아니다. 다만 거짓·과장 광고, 개별상품 정보 미제공, 청약철회 제한, 후기 조작은 공정위 제재 대상 | 공정위 보도자료(2017) · 포켓몬코리아 의결(2023, 과태료 100만원) |
| 통신판매업 신고 | 원칙적 의무. 직전년도 거래 50회 미만이거나 간이과세자면 면제. 미신고 시 3천만원 이하 벌금 | 전자상거래법 제12조 · 찾기쉬운 생활법령정보 |
| 오리파(카드 뽑기) | 판매를 직접 금지하는 법은 없다. 쟁점은 ⑴ 도박성 ⑵ 확률·환원율 표시 ⑶ 포인트 회수·바이백 | 로톡 변호사 답변 다수(2026) · 시대 보도(2026-11-04) |
| 바이백 | 뽑은 카드를 판매자가 현금으로 되사면 **도박장 개설죄(형법 247조)** 성립. 손님도 도박죄 대상 | 시대 보도(2026-11-04), 경찰 관계자 언급 |
| 확률·환원율 표시 | 실제와 다른 확률·환원율 광고는 특정상거래법 §12·표시광고법 §5 위반. 일본은 2026년 집단소송으로 현실화 | 리트 법률사무소 분석 · 일본 5개사 집단소송(2026-09) |
| 경품·특전 | "모아야 보너스"식 카드 맞추기(콤프리트)는 금액과 무관하게 금지. 일반 현상(懸賞)은 최고 10만원·총액 2% 한도 | 소비자청 해설 · 리트 법률사무소 |
| 가품·레플리카 | 상표법 위반. 라부부 가품에서 기준치 344배 DEHP 검출 사례(관세청, 2025-11) | 관세청 보도 |
| 미성년자 | 계약 시 법정대리인 동의 없으면 취소 가능함을 고지해야 함. 일본 오리파 일부사는 미성년 이용 전면 중단 | 전자상거래법 §13③ · 일본 보도 |
| YouTube | 미인증 도박·베팅 사이트로 유도하는 링크·로고·구두 언급 금지. 도박 묘사 콘텐츠는 연령제한(2025-11-17 디지털 굿즈까지 확대). 경품 이벤트는 무료 참가·YouTube 미보증 명시 | YouTube 정책 페이지 · 2025-03/2025-11 공지 |
| 정보 사이트 운영 | 판매 채널을 모아 소개만 하는 것은 가능하지만, 레플리카·사설 도박 채널을 함께 띄우면 방조 소지. 광고비를 받으면 책임이 커짐 | 2026-12-16 법적 검토(내부 조사) |

**실무 체크리스트**
1. 통신판매업 신고번호·상호·연락처를 방송·판매 페이지에 상시 노출.
2. 구좌 수·1구 가격·상품 구성표·확률(또는 환원율)·시세 기준일을 방송 전에 고정 공지.
3. 바이백·현금 매입·포인트 환금 기능은 만들지 않는다(가장 확실한 도박 리스크 차단).
4. 청약철회 조건(개봉 후 제한)을 결제 전에 고지하고, 미성년자 결제 취소 고지를 넣는다.
5. 레플리카·가품은 취급도 홍보도 하지 않는다.
6. 주류·담배·의약품은 구성품으로 쓰지 않는다.
7. 방송 중 확률·잔여 수량을 실시간으로 갱신한다(허위 잔여 표시가 가장 흔한 위반).

## 5. 이번 조사에서 새로 확인된 것

- **장르 지도가 5개에서 14개로 늘었다.** 기존 5개(TCG·스포츠·아트토이·쿠지·K-POP) 밖에 애니굿즈깡, 레고·프라모델, 진주·원석 스쿱, 뷰티·문구 스쿱, 레트로·팔레트, 국내 이색뽑기가 실재하는 별도 시장으로 확인됐다.
- **일본 オリパ가 한국보다 훨씬 두껍다.** 실측 채널 57개가 일본이고, 일본 트레이딩카드 시장은 2025년도 3,384억엔(일본완구협회). 온라인 오리파는 별도 통계가 없어 업계 추정으로 수백억엔 규모이며, 2026년 집단소송으로 표시 규제가 쟁점이 됐다.
- **해외 라이브커머스는 플랫폼이 곧 가게다.** Whatnot 2025년 라이브 GMV 8억 달러, 라이브커머스 시장 220억 달러의 60%. 미국에서 월 640만 장 스포츠카드 거래. 국내처럼 "유튜브 방송 + 카톡 주문"으로 나뉘어 있지 않다.
- **국내 TCG 대리깡은 여전히 포켓몬·원피스 양강**이고, 신규 타이틀(유희왕·MTG·디지몬·바이스)은 채널 수가 적고 단가 회전도 낮다.
- **레고·패션 럭키백은 유튜브 라이브 시장이 사실상 비어 있다.** 검색으로 잡히는 것은 개봉 쇼츠·리뷰이고, 판매는 스마트스토어·카톡·중고거래로 나가 있다. 이 공백은 콘텐츠로 선점할 여지가 있는 반대로, 라이브 판매 벤치마크할 채널이 없다는 뜻이기도 하다.
- **K-POP 앨범깡은 개인 팬 계정이 시장을 만들고 상업 채널이 따라가는 구조.** 포토카드 평균 거래 4만 2,000원, 2025년 거래 160만 건(+93%). 판매는 포카마켓·번개장터가 담당한다.
- **아트토이 랜덤박스는 리셀 시세에 종속된다.** 라부부 리셀가가 17만원→2만 6,000원으로 무너진 뒤 판매량이 10분의 1로 줄었다는 리셀러 증언(한경, 2025-12).

## 6. 한계와 미확인

- 라이브 판정은 각 채널의 **최근 업로드 12개**를 기준으로 했다. 12개 밖에서 라이브를 했거나, 라이브 다시보기를 지운 채널은 '업로드만 확인'으로 남았다.
- 국가(`country`)는 YouTube가 채널에 공개한 값이며, 미표기 채널 23개는 설명란 언어로 추정했다(JSON `country_inferred: true`).
- 가격은 **방송 제목·채널 설명에 적힌 값**만 집계했다. 실제 결제 단가·환원율은 판매 페이지에서 확인해야 한다.
- 국내 오리파의 사행성 판단은 법조계 의견이 갈린다(2026-11 보도). 본 백서는 "위법/적법"을 단정하지 않고 확인된 사례와 쟁점만 적었다.
- 원본 데이터: `work/unboxing_all/` (검색 원문 `raw/s_*.json`, 채널·영상 실측 `raw/ch_*.json`·`raw/pl_*.json`·`raw/vids.json`, 집계 `summary.json`).
