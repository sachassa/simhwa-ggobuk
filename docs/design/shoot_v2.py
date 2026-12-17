"""
랭퀸누님 포털 목업 v2 (밝은 팝 톤) 캡처 스크립트
- PC 1440 / 모바일 390, device_scale_factor=2
- 결과: downloads/rankqueen_v2_*.png + docs/design/screenshots/rankqueen_v2_*.png
실행:
  PLAYWRIGHT_BROWSERS_PATH=<chromium> LD_LIBRARY_PATH=<libs> python3 docs/design/shoot_v2.py
"""
import pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent
SHOTS = ROOT / "screenshots"
DL = ROOT.parents[2] / "downloads"
SHOTS.mkdir(exist_ok=True)
DL.mkdir(exist_ok=True)

URL = (ROOT / "portal-mockup.html").as_uri()

PC = [
    ("home", "rankqueen_v2_home_pc.png"),
    ("map", "rankqueen_v2_map_pc.png"),
    ("shop", "rankqueen_v2_shop_pc.png"),
    ("community", "rankqueen_v2_community_pc.png"),
    ("ranking", "rankqueen_v2_ranking_pc.png"),
    ("live", "rankqueen_v2_live_pc.png"),
    ("encyclopedia", "rankqueen_v2_encyclopedia_pc.png"),
]

with sync_playwright() as p:
    b = p.chromium.launch()
    for view, name in PC:
        pg = b.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=2)
        pg.goto(f"{URL}#{view}")
        pg.wait_for_load_state("networkidle")
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(500)
        for out in (DL / name, SHOTS / name):
            pg.screenshot(path=str(out), full_page=True)
        print("PC", view, name)
        pg.close()

    # 모바일 첫 화면(390×844): 하단 탭바가 고정된 실제 폰 화면 그대로
    pg = b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    pg.goto(f"{URL}#home")
    pg.wait_for_load_state("networkidle")
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(500)
    for out in (DL / "rankqueen_v2_mobile_first.png", SHOTS / "rankqueen_v2_mobile_first.png"):
        pg.screenshot(path=str(out))
    print("MOBILE-FIRST rankqueen_v2_mobile_first.png")
    pg.close()

    # 모바일 홈: 탭바를 문서 끝에 고정해 한 장에 담는다
    pg = b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    pg.goto(f"{URL}#home")
    pg.wait_for_load_state("networkidle")
    pg.add_style_tag(content=".tabbar{position:static!important;margin-top:10px}.view{padding-bottom:0!important}body{padding-bottom:0!important}")
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(500)
    for out in (DL / "rankqueen_v2_mobile.png", SHOTS / "rankqueen_v2_mobile.png"):
        pg.screenshot(path=str(out), full_page=True)
    print("MOBILE rankqueen_v2_mobile.png")
    pg.close()
    b.close()
