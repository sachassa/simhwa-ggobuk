# 랭퀸누님 포털·확장프로그램 설계 문서 (docs/design)

| 파일 | 내용 |
|---|---|
| `rankqueen-portal-spec.md` | 통합 포털 상세 기획서 — 벤치마킹 9곳 분석 매트릭스, IA, 화면·기능 명세 6종(메인·상세·커뮤니티·팝업·회원가입·수익화·운영), 신뢰 장치, 데이터 모델, 비기능, 단계별 오픈, 확정 필요 결정 |
| `rankqueen-extension-spec.md` | 크롬 확장프로그램 설계 — Manifest V3, 최소 권한, 팝업 380×540, 유튜브 배지, 옵션, 스토어 등록·심사 |
| `storyboard.md` | PC 1440 / 모바일 390 화면별 텍스트 와이어프레임, 영역 번호·치수·버튼 동작·빈 상태·인터랙션 매트릭스 |
| `portal-mockup.html` | **최신 v2 목업 (밝은 팝 핑크/퍼플 톤 · 2026-12-18)** — 상단 7대 메뉴(홈·랭킹·라이브·편성표·도감·시세·매장지도·온라인 샵·커뮤니티), 매장지도 2분할, 온라인 샵 아웃링크 카탈로그, 커뮤니티 Lv.1~5·파트너 배지, 광고(AD) 자리. 최종 로고 `assets/rankqueen_final_logo_jua.png` |
| `screenshots/` | v2 목업을 Playwright로 렌더한 캐처 10장 (`rankqueen_v2_*.png`, PC 1440 · 모바일 390, 2x) — 라이브·편성표는 PC `live_pc` + 모바일 `live_mobile` 두 장(ON AIR·채널 소개 검수용) |
| `shoot_v2.py` | v2 목업 캐처 재생성 스크립트 |
| `samples/portal-mockup-dark-v1.html` | 초기 다크 톤 목업 (보관용, v2로 대체) |
| `samples/extension-mockup.html` | 확장 팝업(380×540)·빈 상태·유튜브 시청 페이지 배지 목업 |
| `samples/images/*.png` | 위 목업을 Playwright로 렌더한 캡처 13장 |

히어로·프로모·확장 배너 이미지는 `docs/assets/rankqueen/`의 실물 자산을 목업에서 직접 참조한다(상대경로 `../../assets/rankqueen/`).

## 목업 여는 법
```
python3 -m http.server 8000 --directory docs/design
# v2 (밝은 팝 톤): http://localhost:8000/portal-mockup.html
# v1 (다크, 보관):  http://localhost:8000/samples/portal-mockup-dark-v1.html
```
- v2 화면 전환: `#home` `#ranking` `#live` `#encyclopedia` `#map` `#shop` `#community` (상단 메뉴·모바일 탭바로도 이동)
- v1 쿼리: `?clean=1`, `?clean=1&modal=detail&id=4`, `?modal=join|login|ext|notice`
- 데이터: `data/unboxing_channels.json`(2026-12-17 실측, 국내 183채널) 중 12개. 후기·커뮤니티 글·영상 썸네일은 화면 확인용 예시다.
- **v2의 모든 채널·매장·상품·순위·시세·인원은 `예시` 배지가 붙은 가상 데이터다. 실제 수치로 인용하지 말 것.**

## 캡처 다시 만들기
```
pip install playwright && playwright install chromium
# v2 (밝은 팝 톤 10장: PC 7 + 모바일 3 — 홈/첫화면/라이브)
# 캡처는 ON AIR 펄스 애니메이션을 끈 정지 프레임으로 뽑고, downloads/와 screenshots/에 같은 바이트로 저장한다
PLAYWRIGHT_BROWSERS_PATH=<chromium 경로> LD_LIBRARY_PATH=<nss/nspr 경로> \
  RANKQUEEN_DL_DIR=<워크스페이스>/downloads python3 docs/design/shoot_v2.py
# v1 (다크 톤 13장)
python3 docs/design/samples/shoot.py
```
리눅스에서 `libnspr4.so` 오류가 나면 `LD_LIBRARY_PATH`에 nss/nspr 라이브러리 경로를 지정해 실행한다.

### v2 목업 폰트·로고
- 폰트: `assets/fonts/` (DoHyeon 디스플레이 · NanumGothic Bold/ExtraBold 본문) — 오프라인 렌더용으로 저장소에 포함
- 로고: `assets/rankqueen_final_logo_jua.png` (주아체 워드마크 + 금테 캐릭터, 2026-12-18 최종 확정) · 히어로 캐릭터는 `assets/rankqueen_character_only.png`
