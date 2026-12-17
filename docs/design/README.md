# 랭퀸누님 포털·확장프로그램 설계 문서 (docs/design)

| 파일 | 내용 |
|---|---|
| `rankqueen-portal-spec.md` | 통합 포털 상세 기획서 — 벤치마킹 9곳 분석 매트릭스, IA, 화면·기능 명세 6종(메인·상세·커뮤니티·팝업·회원가입·수익화·운영), 신뢰 장치, 데이터 모델, 비기능, 단계별 오픈, 확정 필요 결정 |
| `rankqueen-extension-spec.md` | 크롬 확장프로그램 설계 — Manifest V3, 최소 권한, 팝업 380×540, 유튜브 배지, 옵션, 스토어 등록·심사 |
| `storyboard.md` | PC 1440 / 모바일 390 화면별 텍스트 와이어프레임, 영역 번호·치수·버튼 동작·빈 상태·인터랙션 매트릭스 |
| `samples/portal-mockup.html` | 실물 열어 보는 포털 목업 (메인 PC/모바일, 채널 상세 모달, 회원가입·로그인, 외부링크 고지, 이벤트 팝업) |
| `samples/extension-mockup.html` | 확장 팝업(380×540)·빈 상태·유튜브 시청 페이지 배지 목업 |
| `samples/images/*.png` | 위 목업을 Playwright로 렌더한 캡처 13장 |

히어로·프로모·확장 배너 이미지는 `docs/assets/rankqueen/`의 실물 자산을 목업에서 직접 참조한다(상대경로 `../../assets/rankqueen/`).

## 목업 여는 법
```
python3 -m http.server 8000 --directory docs/design/samples
# http://localhost:8000/portal-mockup.html
```
- 쿼리: `?clean=1`(상단 시안 바 숨김), `?clean=1&modal=detail&id=4`, `?modal=join|login|ext|notice`
- 데이터: `data/unboxing_channels.json`(2026-12-17 실측, 국내 183채널) 중 12개. 후기·커뮤니티 글·영상 썸네일은 화면 확인용 예시다.

## 캡처 다시 만들기
```
pip install playwright && playwright install chromium
python3 docs/design/samples/shoot.py
```
리눅스에서 `libnspr4.so` 오류가 나면 `LD_LIBRARY_PATH`에 nss/nspr 라이브러리 경로를 지정해 실행한다.
