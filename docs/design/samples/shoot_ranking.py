#!/usr/bin/env python3
"""랭퀸누님 포털 — 랭킹 · 도감·시세 · 매장 · 커뮤니티 시안 캡처.

사용:
    LD_LIBRARY_PATH=/workspace/work/libs python3 docs/design/samples/shoot_ranking.py
출력: <workspace>/downloads/*.png
"""
import os

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "file://" + HERE + "/"
OUT = os.path.abspath(os.path.join(HERE, "../../../../../downloads")) + "/"

# name, query, width, scroll(selector|None), offset, fit(selector|"page"|None)
SHOTS = [
    ("rankqueen_ranking_pc_live", "?clean=1&view=ranking&rtab=live", 1440, None, 0, "page"),
    ("rankqueen_ranking_pc_cat", "?clean=1&view=ranking&rtab=cat", 1440, None, 0, "page"),
    ("rankqueen_ranking_pc_hot", "?clean=1&view=ranking&rtab=hot", 1440, None, 0, "page"),
    ("rankqueen_encyclopedia_pc", "?clean=1&view=encyclopedia", 1440, None, 0, "page"),
    ("rankqueen_offline_stores_pc", "?clean=1&view=offline", 1440, None, 0, "page"),
    ("rankqueen_home_community_pc", "?clean=1", 1440, "#hub", 96, "#hub"),
    ("rankqueen_ranking_mobile", "?clean=1&view=ranking&rtab=live", 390, None, 0, "fullpage"),
]


def main() -> None:
    os.makedirs(OUT, exist_ok=True)
    exe = "/workspace/work/pw/chromium-1255/chrome-linux64/chrome"
    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path=exe if os.path.exists(exe) else None,
            args=["--no-sandbox"],
        )
        errors = []
        for name, query, width, scroll, off, fit in SHOTS:
            height0 = 900 if width > 500 else 844
            page = browser.new_page(
                viewport={"width": width, "height": height0},
                device_scale_factor=1 if width > 500 else 2,
            )
            page.on("pageerror", lambda e, n=name: errors.append(f"{n}: {e}"))
            page.goto(BASE + "portal-mockup.html" + query)
            page.wait_for_timeout(1300)

            if fit == "fullpage":
                # 고정 하단 탭바가 본문을 가리지 않도록 캡처용으로만 static 처리
                page.evaluate("() => { const t=document.querySelector('.tabbar'); if(t) t.style.position='static'; document.body.style.paddingBottom='0'; }")
                page.wait_for_timeout(200)
                page.screenshot(path=OUT + name + ".png", full_page=True)
            elif fit == "page":
                h = page.evaluate("() => Math.ceil(document.querySelector('footer').getBoundingClientRect().bottom + window.scrollY)")
                page.set_viewport_size({"width": width, "height": min(int(h), 2600)})
                page.wait_for_timeout(300)
                page.screenshot(path=OUT + name + ".png")
            else:
                # 높이를 먼저 확정한 뒤 스크롤해서 상단 정렬이 밀리지 않게 한다
                h = page.evaluate(
                    "([sel, off]) => Math.ceil(document.querySelector(sel).getBoundingClientRect().height + off + 26)",
                    [fit, off],
                )
                page.set_viewport_size({"width": width, "height": min(int(h), 2600)})
                page.wait_for_timeout(250)
                page.evaluate(
                    """([sel, off]) => {
                        const el = document.querySelector(sel);
                        if (el) window.scrollTo(0, el.getBoundingClientRect().top + window.scrollY - off);
                    }""",
                    [scroll, off],
                )
                page.wait_for_timeout(400)
                page.screenshot(path=OUT + name + ".png")

            overflow = page.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
            print(f"{name}: saved overflow-x={overflow}")
            page.close()
        browser.close()
        print("JS ERRORS: " + (", ".join(errors) if errors else "none"))
    print("saved to", OUT)


if __name__ == "__main__":
    main()
