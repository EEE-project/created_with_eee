#!/usr/bin/env python3
"""Check in a real browser that the loading overlay (tools/_loader.py) reloads a page that cannot start, and only then. Read-only, no network, about a minute.

The page is made up: a start script that imports one file and draws the lesson, one more preloaded file, and the overlay. A local server answers 503 where a case
says so. The count of requests for index.html is the count of page loads.

Usage:
    ~/.venv/eee/bin/python tools/check-loader-retry.py      # or: make check-loader-retry

Needs Playwright with Chromium. Exit status 0: every case behaves; 1: a case does not; 2: it cannot run here.
"""
import http.server
import sys
import threading

import _loader

PAGE = _loader.add_loader('<!DOCTYPE html><html><head><title>t</title><link rel="modulepreload" href="extra.js"><script type="module" src="start.js"></script>'
                          '</head><body><div id="root"></div></body></html>')
START = 'import "./dep.js"; document.getElementById("root").innerHTML = "<marimo-ui-element>lesson</marimo-ui-element>";'
NO_LESSON = 'import "./dep.js";'
NO_STORAGE = 'Object.defineProperty(window, "sessionStorage", {get() { throw new Error("blocked"); }});'
LATE_IMPORT_FAILS = 'window.dispatchEvent(new Event("vite:preloadError"))'

# name, files that answer 503 (how many times; -1 = always), start script, browser setup, JavaScript to run after the first load, page loads expected
CASES = [
    ("every file arrives: no reload", {}, START, None, None, 1),
    ("a file of the start script fails once: one reload, then the lesson", {"dep.js": 1}, START, None, None, 2),
    ("it fails every time: one reload, no loop", {"dep.js": -1}, START, None, None, 2),
    ("a preload the page does not need fails: no reload", {"extra.js": 1}, START, None, None, 1),
    ("a later import fails before the lesson shows: one reload", {}, NO_LESSON, None, LATE_IMPORT_FAILS, 2),
    ("a later import fails after the lesson shows: no reload", {}, START, None, LATE_IMPORT_FAILS, 1),
    ("no session storage (a sandboxed frame): no reload", {"dep.js": -1}, START, NO_STORAGE, None, 1),
]


def serve(files: dict, faults: dict, loads: list) -> http.server.ThreadingHTTPServer:
    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            name = self.path.split("?")[0].lstrip("/")
            if name == "index.html":
                loads.append(name)
            status = 503 if faults.get(name) else 200 if name in files else 404
            if faults.get(name):
                faults[name] -= 1
            body = files[name].encode("utf-8") if status == 200 else b""
            self.send_response(status)
            self.send_header("Content-Type", "text/html; charset=utf-8" if name.endswith(".html") else "text/javascript")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


def main() -> None:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError as err:
        print(f"cannot run here: {err} (use ~/.venv/eee/bin/python)", file=sys.stderr)
        sys.exit(2)
    failed = 0
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for name, faults, start, setup, later, expected in CASES:
            loads: list = []
            files = {"index.html": PAGE, "start.js": start, "dep.js": "export default 1;", "extra.js": "export default 2;"}
            server = serve(files, dict(faults), loads)
            context = browser.new_context()
            if setup:
                context.add_init_script(setup)
            page = context.new_page()
            page.goto(f"http://127.0.0.1:{server.server_address[1]}/index.html")
            if later:
                page.wait_for_timeout(500)
                page.evaluate(later)
            page.wait_for_timeout(7000)  # the reload comes 3 s after the failure; a loop would show a third load by now
            lesson = page.locator("marimo-ui-element").count()
            ok = len(loads) == expected and (lesson == 1 or faults.get("dep.js") == -1 or start == NO_LESSON)
            failed += not ok
            print(f"{'ok  ' if ok else 'FAIL'} {name} (page loads: {len(loads)}, lesson on screen: {bool(lesson)})")
            context.close()
            server.shutdown()
            server.server_close()
        browser.close()
    print(f"\n{len(CASES) - failed} of {len(CASES)} cases behave")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
