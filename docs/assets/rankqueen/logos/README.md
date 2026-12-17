# 랭퀸누님 로고 시안 8종

`rankqueen.kr` 헤더·파비콘·배너에 넣을 `랭퀸누님` 로고 시안 모음이다.
같은 파일이 `downloads/`에도 있고, 전체 비교 시트는 `rankqueen_logo_sheet.png`(1680×2086)다.

## 파일

| # | 컨셉 | 파일 | 크기(px) | 쓰는 곳 |
| --- | --- | --- | --- | --- |
| 1 | 글씨형 · 다크 네온/골드 (퀸 위 왕관 포인트) | `1_wordmark_dark_neon.png` | 1600×640 | 다크 헤더 |
| 1 | 같은 로고 배경 없는 버전 | `1_wordmark_dark_neon_transparent.png` | 1556×632 | 사이트 헤더 합성용 |
| 2 | 글씨형 · 팝 핑크/퍼플 (둥근 레터링 + 카드·반짝이) | `2_wordmark_pop_pink.png` | 1600×640 | 밝은 헤더 |
| 2 | 같은 로고 배경 없는 버전 | `2_wordmark_pop_pink_transparent.png` | 745×195 | 사이트 헤더 합성용 |
| 3 | 그림형 · 다워니 캐릭터 SD 엠블럼 + 텍스트 | `3_chibi_emblem_lockup.png` | 1600×640 | 헤더·소개 배너 |
| 3 | 같은 엠블럼 정사각 배지 | `3_chibi_emblem_badge_1200.png` | 1200×1200 | 프로필·썸네일 |
| 4 | 그림형 · 럭셔리 문장(Crest) + RQ 모노그램 | `4_crest_luxury_lockup.png` | 1600×640 | 하이엔드 톤 헤더 |
| 5 | 미니멀 플랫 심볼(왕관+카드팩+▶) + 텍스트 | `5_minimal_flat_lockup.png` | 1600×640 | 밝은 배경 안내 |
| 5 | 같은 심볼 아이콘(화이트 배경) | `5_minimal_icon_512.png` | 512×512 | 파비콘·앱 아이콘 |
| 5 | 같은 심볼 아이콘(다크 배경) | `5_minimal_icon_dark_512.png` | 512×512 | 다크 파비콘·유튜브 프로필 |
| 6 | 레트로 아케이드 픽셀(뽑기 기계 + 픽셀 타이포) | `6_retro_arcade_lockup.png` | 1600×640 | 이벤트·가챠 코너 |
| 7 | 3D 광택 메탈 배지(크롬 왕관 + 홀로그램 카드팩) | `7_glossy_3d_lockup.png` | 1600×640 | 유튜브 워터마크·스플래시 |
| 8a | 헤더 적용 샘플 · 다크 골드(1번 로고) | `8a_header_dark_gold.png` | 1920×620 | 상단 바 + 슬로건 |
| 8b | 헤더 적용 샘플 · 밝은 팝(2번 로고) | `8b_header_light_pop.png` | 1920×620 | 상단 바 + 슬로건 |
| 8c | 헤더 적용 샘플 · 럭셔리(4번 로고) | `8c_header_luxury_crest.png` | 1920×620 | 상단 바 + 슬로건 |

## 제작 메모

- 생성 수단: 워크스페이스 `images` 명령. Flow(`labs.google/fx/ko/tools/flow`)는 이 작업에서 브라우저 세션이 열리지 않아(`browser not_available`) 쓰지 못했다. 크레딧 소모 없음.
- 그림 요소(왕관·SD 캐릭터·문장·플랫 심볼·픽셀 뽑기 기계·3D 배지)는 `images`로 만들고, 한글 워드마크는 `BlackHanSans`·`DoHyeon`·`NanumGothic`으로 직접 얹었다. 생성 모델이 한글을 깨뜨리는 문제를 피하려는 방식이다.
- SD 캐릭터는 `downloads/flow-character-fullbody.png`를 `--edit`로 넣어 기준 외형(금발 단발·금발 콧수염·근육질·빨간 홀터넥 원피스·왕관)을 유지했다.
- 슬로건은 포털 문구 `국내 대리깡 라이브 한눈에`를 썼다.

## 재생성

```bash
cd /workspace/work/rankqueen-logos
python3 build_12.py && python3 build_345.py && python3 build_67.py && python3 build_8.py && python3 build_sheet.py
```
