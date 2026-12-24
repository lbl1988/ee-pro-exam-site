"""Static site smoke/regression test with Python Playwright + Chromium."""
import json
import os
import shutil
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OLD_NOTE = "legacy note preserved"

class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

def main():
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(ROOT)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{server.server_port}/"
    executable = os.getenv("CHROMIUM_PATH") or shutil.which("chromium") or shutil.which("google-chrome")
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(executable_path=executable, headless=True, args=["--no-sandbox"])
            for width,height in [(1280,900),(390,844)]:
                page = browser.new_page(viewport={"width":width,"height":height}, ignore_https_errors=True, accept_downloads=True)
                errors = []
                page.on("pageerror", lambda err: errors.append(str(err)))
                # Do not play external videos during regression testing.
                page.route("https://player.bilibili.com/**", lambda route: route.abort())
                # Optional local snapshots of the same remote CSS/JS for offline CI.
                cdn_dir = os.getenv("EE_TEST_CDN_DIR")
                if cdn_dir:
                    page.route("https://cdn.tailwindcss.com**", lambda route: route.fulfill(path=str(Path(cdn_dir)/"ee-tailwind.js"),content_type="application/javascript"))
                    page.route("https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css", lambda route: route.fulfill(path=str(Path(cdn_dir)/"ee-fontawesome.css"),content_type="text/css"))
                    page.route("https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/webfonts/**",lambda route:route.abort())
                page.goto(url, wait_until="domcontentloaded")
                page.evaluate("""() => {
                  localStorage.setItem('ee_pro_notes', JSON.stringify({'paper:p25-gp-am':'legacy note preserved','paper:p26-common-am':'archived foundation paper note','live:live26-basic-public':'archived foundation course note'}));
                  localStorage.setItem('ee_pro_progress', JSON.stringify({'paper:p25-gp-am':'done','paper:p26-common-am':'learning','live:live26-basic-public':'done'}));
                }""")
                page.reload(wait_until="domcontentloaded")
                page.wait_for_selector("#app h1")
                page.wait_for_function("getComputedStyle(document.querySelector('#app .grid')).display === 'grid'", timeout=15000)
                def click_nav(name):
                    page.locator(f'[data-tab="{name}"]').click()
                def app_text():
                    return page.locator("#app").inner_text()
                def check_width(section):
                    size=page.evaluate("() => ({doc:document.documentElement.scrollWidth,view:window.innerWidth})")
                    assert size["doc"] <= size["view"]+2, (width,section,size)
                click_nav("live")
                page.locator("button[onclick=\"setCourseYear('2026')\"]").click()
                assert page.locator("#app button:has-text('学习笔记与进度')").count()==4
                assert page.get_by_role("button", name="基础考试", exact=True).count()==0
                page.locator("#search").fill("公共基础")
                assert page.locator("#app button:has-text('学习笔记与进度')").count()==0
                page.locator("#search").fill("")
                page.locator("button[onclick=\"setFilter('category','供配电')\"]").click()
                assert page.locator("#app button:has-text('学习笔记与进度')").count()==3
                check_width("courses")
                page.locator("button[onclick=\"openLiveDetail('live26-gp-catalog')\"]").first.click()
                assert page.locator("#app iframe").count()==0
                page.locator("#noteArea").fill("new course note")
                page.wait_for_timeout(700)
                page.get_by_role("button", name="已学完", exact=True).click()
                click_nav("papers")
                page.locator("button[onclick='setPaperYear(2026)']").click()
                assert page.locator("#app button:has-text('学习笔记与进度')").count()==2
                assert "公共基础" not in app_text() and "专业基础" not in app_text()
                assert page.get_by_role("button", name="专业案例", exact=True).count()==1
                page.locator("button[onclick=\"setPaperType('专业案例')\"]").click()
                assert page.locator("#app button:has-text('学习笔记与进度')").count()==0
                assert page.locator("#app li:has-text('待核验')").count()==4
                page.locator("button[onclick=\"setPaperType('all')\"]").click()
                assert page.locator("#app li:has-text('待核验')").count()==6
                page.locator("button[onclick=\"setPaperCat('供配电')\"]").click()
                assert page.locator("#app button:has-text('学习笔记与进度')").count()==1
                page.locator("#search").fill("专业知识")
                assert page.locator("#app button:has-text('学习笔记与进度')").count()==1
                page.locator("#search").fill("")
                check_width("papers")
                page.locator("button[onclick=\"openPaperDetail('p26-gp-know-am')\"]").first.click()
                assert page.locator("#app iframe").count()==0
                assert page.locator('#app a[href="https://www.hqwx.com/dqgcs-kaoshi/ziliaolm/1470069.html"]').count()==1
                page.locator("#noteArea").fill("new paper note")
                page.wait_for_timeout(700)
                page.get_by_role("button", name="学习中", exact=True).click()
                click_nav("notes")
                assert "new course note" in app_text() and "new paper note" in app_text()
                assert OLD_NOTE in app_text()
                assert "archived foundation paper note" in app_text()
                assert "archived foundation course note" in app_text()
                page.get_by_text("（基础考试历史笔记）2026年公共基础真题解析", exact=True).click()
                assert page.locator("#noteArea").input_value()=="archived foundation paper note"
                assert page.locator("#app iframe").count()==0
                click_nav("notes")
                with page.expect_download() as download:
                    page.get_by_role("button", name="导出笔记与进度").click()
                backup = json.loads(Path(download.value.path()).read_text())
                assert backup["format"]=="ee-pro-study-backup" and backup["version"]==1
                assert backup["notes"]["paper:p25-gp-am"]==OLD_NOTE
                page.once("dialog", lambda dialog: dialog.accept())
                page.locator('input[type="file"]').set_input_files({"name":"study.json","mimeType":"application/json","buffer":json.dumps(backup).encode()})
                page.wait_for_function("document.body.textContent.includes('备份已导入')")
                page.get_by_text("2026年供配电专业知识上午卷解析", exact=True).click()
                assert page.locator("#noteArea").input_value()=="new paper note"
                click_nav("manuals")
                page.locator("#search").fill("DL/T 5222-2021")
                assert page.locator("#app .font-mono").count()==1
                page.locator("#search").fill("GB/T 14285-2023")
                assert "现行" in app_text() and "2026考试指定版本待核验" in app_text()
                page.locator("#search").fill("")
                check_width("manuals")
                click_nav("guide")
                assert "60/100分" in app_text()
                assert "2026-11-01" in app_text()
                assert page.locator('#app a[href="https://github.com/lbl1988/EE-Exam-Basic"]').count()==1
                assert "公共基础" not in app_text() and "专业基础" not in app_text()
                assert "待官方公告" in app_text()
                check_width("guide")
                click_nav("plan")
                click_nav("share")
                click_nav("chapters")
                click_nav("home")
                check_width("home")
                page.reload(wait_until="domcontentloaded")
                data = page.evaluate("() => ({notes:JSON.parse(localStorage.getItem('ee_pro_notes')),progress:JSON.parse(localStorage.getItem('ee_pro_progress'))})")
                assert data["notes"]["paper:p25-gp-am"]==OLD_NOTE
                assert data["progress"]["paper:p25-gp-am"]=="done"
                assert data["notes"]["live:live26-basic-public"]=="archived foundation course note"
                assert data["notes"]["paper:p26-common-am"]=="archived foundation paper note"
                assert data["notes"]["live:live26-gp-catalog"]=="new course note"
                assert data["progress"]["live:live26-basic-public"]=="done"
                assert data["progress"]["paper:p26-common-am"]=="learning"
                assert data["progress"]["live:live26-gp-catalog"]=="done"
                assert data["notes"]["paper:p26-gp-know-am"]=="new paper note"
                assert data["progress"]["paper:p26-gp-know-am"]=="learning"
                assert not errors, errors
                print(f"PASS {width}x{height}: routes, filters, source links, notes, progress, backup import/export, standard search, schedule and width")
                page.close()
            browser.close()
    finally:
        server.shutdown()
if __name__ == "__main__":
    main()
