#!/usr/bin/env python3
"""랭퀸누님 디자인 목업 캡처 생성기.

사용:
    pip install playwright && playwright install chromium
    python3 docs/design/samples/shoot.py

출력: docs/design/samples/images/*.png
"""
import os

from playwright.sync_api import sync_playwright

BASE = "file://" + os.path.abspath(os.path.dirname(__file__)) + "/"
OUT = os.path.join(os.path.dirname(__file__), "images") + "/"

SHOTS = [
    # name, file, query, viewport, full_page
    ("portal-pc-home", "portal-mockup.html", "?clean=1", (1440, 1560), False),
    ("portal-pc-home-full", "portal-mockup.html", "?clean=1", (1440, 1000), True),
    ("portal-pc-detail", "portal-mockup.html", "?clean=1&modal=detail&id=4", (1440, 1180), False),
    ("portal-pc-join", "portal-mockup.html", "?clean=1&modal=join", (1440, 1000), False),
    ("portal-pc-login", "portal-mockup.html", "?clean=1&modal=login", (1440, 800), False),
    ("portal-pc-ext", "portal-mockup.html", "?clean=1&modal=ext&dom=cardmania.kr", (1440, 760), False),
    ("portal-pc-notice", "portal-mockup.html", "?clean=1&modal=notice", (1440, 860), False),
    ("portal-mobile-home", "portal-mockup.html", "?clean=1", (390, 844), False),
    ("portal-mobile-detail", "portal-mockup.html", "?clean=1&modal=detail&id=4", (390, 844), False),
]


def main() -> None:
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for name, file, query, viewport, full in SHOTS:
            page = browser.new_page(
                viewport={"width": viewport[0], "height": viewport[1]},
                device_scale_factor=1 if viewport[0] > 500 else 2,
            )
            page.goto(BASE + file + query)
            page.wait_for_timeout(1500)
            page.screenshot(path=OUT + name + ".png", full_page=full)
            page.close()

        page = browser.new_page(viewport={"width": 1440, "height": 1000})
        page.goto(BASE + "portal-mockup.html?clean=1")
        page.wait_for_timeout(1200)
        page.evaluate("document.querySelector('#community').scrollIntoView({block:'start'}); window.scrollBy(0,-110)")
        page.wait_for_timeout(300)
        page.screenshot(path=OUT + "portal-pc-community.png")
        page.close()

        page = browser.new_page(viewport={"width": 1440, "height": 1200})
        page.goto(BASE + "extension-mockup.html")
        page.wait_for_timeout(600)
        page.screenshot(path=OUT + "extension-page.png")
        page.locator(".pop").first.screenshot(path=OUT + "extension-popup.png")
        page.locator(".yt").first.screenshot(path=OUT + "extension-youtube-badge.png")
        page.close()
        browser.close()
    print("saved to", OUT)


if __name__ == "__main__":
    main()
