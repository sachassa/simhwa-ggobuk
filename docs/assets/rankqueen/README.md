# 랭퀸누님 배너·샘플 이미지

`랭퀸누님`(합법 라이브 대리깡·랜덤박스 통합 포털 + 유튜브 브랜드 채널)용 이미지 세트다.
다워니 캐릭터 기준 외형(금발 단발·금발 콧수염·근육질 체형·빨간 홀터넥 원피스·빨간 하이힐)을 유지한 채
장면만 바꿔 생성했고(`images --edit downloads/flow-character-fullbody.png`), 결과마다 육안 검수했다.

## 파일

| 파일 | 용도 | 크기(px) | 비고 |
| --- | --- | --- | --- |
| `rankqueen_profile.png` | 유튜브 채널 프로필·브랜드 마스코트 대표컷 | 1024×1024 | 왕관·카드팩·블라인드박스, 네온 퍼플/골드 스튜디오 |
| `rankqueen_profile_1080.png` | 같은 컷 확대본(업로드 규격) | 1080×1080 | 업스케일 |
| `rankqueen_portal_hero_pc.png` | 포털 PC 히어로 배너(텍스트 없음) | 1920×1080 | 왼쪽 여백 = 카피 자리 |
| `rankqueen_portal_hero_pc_text.png` | 같은 배너 + 한글 카피 | 1920×1080 | "랭퀸누님 / 국내 대리깡 라이브 한눈에" |
| `rankqueen_portal_promo_banner.png` | 자체 채널·정품 라이브 프로모션 배너(텍스트 없음) | 1920×1080 | 카드·박스 테이블, 엄지척 포즈 |
| `rankqueen_portal_promo_banner_text.png` | 같은 배너 + 한글 카피 | 1920×1080 | "지금 켜진 라이브 / 바로 보러 가기" |
| `rankqueen_chrome_ext_banner.png` | 크롬 확장프로그램 소개용 배너(텍스트 없음) | 1920×1080 | 모니터·LIVE·알림 아이콘 |
| `rankqueen_chrome_ext_banner_text.png` | 같은 배너 + 한글 카피 | 1920×1080 | "크롬에서 바로 / 라이브 알림 받기" |
| `rankqueen_og_1200x630.png` | 카톡·SNS 공유 OG 카드(텍스트 없음) | 1200×630 | 확장프로그램 배너에서 크롭 |
| `rankqueen_og_1200x630_text.png` | 같은 OG 카드 + 한글 카피 | 1200×630 | "랭퀸누님 / 국내 대리깡 라이브 한눈에" |
| `rankqueen_mobile_pop_banner.png` | 모바일 밝은 톤 포털 상단 배너(텍스트 없음) | 1920×1080 | 라벤더·핑크, 가챠·피규어 소품 |
| `rankqueen_mobile_pop_banner_text.png` | 같은 배너 + 한글 카피 | 1920×1080 | "오늘 뭐 까지? / 랭퀸누님" |
| `rankqueen_youtube_channel_art.png` | 유튜브 채널 아트(워드마크 포함) | 2560×1440 | 안전영역(중앙 1546×423) 안에 카피 배치 |
| `rankqueen_youtube_channel_art_clean.png` | 채널 아트 텍스트 없는 원본 | 2560×1440 | 워드마크 없이 쓸 때 |

## 제작 메모

- 생성 수단: 워크스페이스 `images` 명령(`--edit downloads/flow-character-fullbody.png`). Flow 웹브라우저 세션이 이 작업에서 열리지 않아(`browser not_available`) 같은 목적의 대체 경로로 제작했다. 비용·크레딧 소모 없음.
- 한글 카피는 `BlackHanSans.ttf`(제목)·`NotoSansCJKkr-Regular.ttf`(부제)로 `work/rankqueen-build/build.py`에서 얹었다. 글자는 캐릭터 얼굴을 가리지 않는 여백에만 배치했다.
- 생성 모델이 남긴 작은 반짝이 워터마크는 프로필·모바일 배너에서 인페인팅으로 지웠다.
- 아직 쓰지 않은 것: `downloads/rankqueen_*`의 원본 생성본(가로 1344×756)은 `docs/assets/rankqueen/`의 1920×1080 리사이즈본과 같은 그림이다.
