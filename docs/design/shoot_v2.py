"""
랭퀸누님 포털 목업 v2 (밝은 팝 톤) 캡처 스크립트
- PC 1440 / 모바일 390, device_scale_factor=2
- 결과: downloads/rankqueen_v2_*.png + docs/design/screenshots/rankqueen_v2_*.png (같은 바이트)
- 라이브·편성표는 PC(1440) + 모바일(390) 두 장씩 뽑는다(ON AIR·채널 소개 검수용)
실행:
  PLAYWRIGHT_BROWSERS_PATH=<chromium> LD_LIBRARY_PATH=<libs> \\
  RANKQUEEN_DL_DIR=<워크스페이스>/downloads python3 docs/design/shoot_v2.py
"""
import os
import pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent
SHOTS = ROOT / "screenshots"
# 저장 위치는 RANKQUEEN_DL_DIR 환경변수로 바꿀 수 있다(기본: 저장소 3단계 위 downloads/)
DL = pathlib.Path(os.environ["RANKQUEEN_DL_DIR"]).expanduser() if os.environ.get("RANKQUEEN_DL_DIR") else ROOT.parents[2] / "downloads"
SHOTS.mkdir(exist_ok=True)
DL.mkdir(exist_ok=True)

URL = (ROOT / "portal-mockup.html").as_uri()

# ON AIR 펄스(blink/glow) 때문에 캡처 프레임이 매번 달라진다 → 캡처는 애니메이션을 끈 정지 프레임으로
# (강조는 배지·테두리·그림자 기본 스타일이 담당하므로 정지 화면에서도 동일하게 보인다)
NO_ANIM = "*,*::before,*::after{animation:none!important;transition:none!important}"
# 모바일 전체 캡처: 하단 탭바를 문서 끝에 붙여 한 장에 담는다
TABBAR_STATIC = ".tabbar{position:static!important;margin-top:10px}.view{padding-bottom:0!important}body{padding-bottom:0!important}"

PC = [
    ("home", "rankqueen_v2_home_pc.png"),
    ("map", "rankqueen_v2_map_pc.png"),
    ("shop", "rankqueen_v2_shop_pc.png"),
    ("community", "rankqueen_v2_community_pc.png"),
    ("ranking", "rankqueen_v2_ranking_pc.png"),
    ("live", "rankqueen_v2_live_pc.png"),
    ("encyclopedia", "rankqueen_v2_encyclopedia_pc.png"),
]


def save(pg, name, full_page=True, extra_css=None):
    """한 번 렌더해서 downloads/와 docs/design/screenshots/에 같은 바이트로 저장한다."""
    if extra_css:
        pg.add_style_tag(content=extra_css)
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(500)
    data = pg.screenshot(full_page=full_page)
    for out in (DL / name, SHOTS / name):
        out.write_bytes(data)


with sync_playwright() as p:
    b = p.chromium.launch()

    for view, name in PC:
        pg = b.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=2)
        pg.goto(f"{URL}#{view}")
        pg.wait_for_load_state("networkidle")
        pg.add_style_tag(content=NO_ANIM)
        save(pg, name)
        print("PC", view, name)
        pg.close()

    # 모바일 첫 화면(390×844): 하단 탭바가 고정된 실제 폰 화면 그대로
    pg = b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    pg.goto(f"{URL}#home")
    pg.wait_for_load_state("networkidle")
    pg.add_style_tag(content=NO_ANIM)
    save(pg, "rankqueen_v2_mobile_first.png", full_page=False)
    print("MOBILE-FIRST rankqueen_v2_mobile_first.png")
    pg.close()

    # 모바일 홈: 탭바를 문서 끝에 고정해 한 장에 담는다
    pg = b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    pg.goto(f"{URL}#home")
    pg.wait_for_load_state("networkidle")
    pg.add_style_tag(content=NO_ANIM + TABBAR_STATIC)
    save(pg, "rankqueen_v2_mobile.png")
    print("MOBILE rankqueen_v2_mobile.png")
    pg.close()

    # 모바일 라이브·편성표(390): ON AIR 배지·채널 소개·세로 편성표 검수용
    pg = b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    pg.goto(f"{URL}#live")
    pg.wait_for_load_state("networkidle")
    pg.add_style_tag(content=NO_ANIM + TABBAR_STATIC)
    save(pg, "rankqueen_v2_live_mobile.png")
    print("MOBILE rankqueen_v2_live_mobile.png")
    pg.close()

    b.close()
