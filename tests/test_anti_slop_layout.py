"""The "after" samples of the anti-slop skill keep the rules that can be measured, in a real browser.

A rule shown by one example must not be broken in another: columns line up, fields and buttons share a height, nothing is
cut off, money and dates are written one way, one primary button, readable contrast. Needs Chrome, Chromium or Edge
(CHROME_BIN overrides); it is skipped on a machine without one, and fails in CI.
"""
from __future__ import annotations

import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "skills" / "anti-slop" / "examples"
SCRIPT = ROOT / "tests" / "anti_slop_layout.js"
WIDTHS = (320, 390, 768, 1366)

# What the L4 "after" was before this check existed: every row placed its own middle column.
OLD_L4 = """
<style>.row span { white-space: nowrap; }
  .row span:first-child { flex: 1; min-width: 0; white-space: normal; }</style>
<div class="card list">
  <div class="row"><span>Front derailleur cable, stainless steel, 1.7 m</span><span>In stock</span><span class="num">€6.50</span></div>
  <div class="row"><span>Front derailleur cable, coated, 1.7 m</span><span>In stock</span><span class="num">€18.00</span></div>
</div>
"""


def browser() -> str | None:
    names = ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome", "msedge")
    paths = [os.environ.get("CHROME_BIN"), *map(shutil.which, names),
             "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
    for base in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        if os.environ.get(base):
            paths += [os.path.join(os.environ[base], p) for p in
                      (r"Google\Chrome\Application\chrome.exe", r"Microsoft\Edge\Application\msedge.exe")]
    return next((p for p in paths if p and os.path.isfile(p)), None)


def measure(binary: str, page: str) -> list[str]:
    frames = "".join(f'<iframe width="{w}" height="900" style="border:0" srcdoc="{html.escape(page)}"></iframe>' for w in WIDTHS)
    wrapper = ('<!doctype html><meta charset="utf-8"><pre id="result"></pre>'
               f"{frames}<script>{SCRIPT.read_text(encoding='utf-8')}</script>")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        path = Path(folder) / "measure.html"
        path.write_text(wrapper, encoding="utf-8")
        command = [binary, "--headless=new", "--disable-gpu", "--no-first-run", "--hide-scrollbars",
                   "--force-prefers-reduced-motion", f"--user-data-dir={Path(folder) / 'profile'}",
                   "--virtual-time-budget=10000", "--dump-dom"]
        if sys.platform.startswith("linux"):
            command.append("--no-sandbox")
        dom = subprocess.run([*command, path.as_uri()], capture_output=True, text=True, encoding="utf-8", timeout=180).stdout
    result = re.search(r'<pre id="result">(.+?)</pre>', dom, re.S)
    if not result:
        raise AssertionError("the browser returned no measurement")
    return json.loads(html.unescape(result[1]))


class LayoutTests(unittest.TestCase):
    def setUp(self) -> None:
        self.browser = browser()
        if not self.browser:
            if os.environ.get("CI"):
                self.fail("no Chrome, Chromium or Edge to measure the examples with")
            self.skipTest("no Chrome, Chromium or Edge")

    def test_every_after_sample_keeps_the_rules(self) -> None:
        for name in ("index.html", "screen-after.html"):
            with self.subTest(name):
                found = measure(self.browser, (EXAMPLES / name).read_text(encoding="utf-8"))
                self.assertEqual([], found, "\n" + "\n".join(found))

    def test_the_check_catches_a_column_that_wanders(self) -> None:
        page = (EXAMPLES / "index.html").read_text(encoding="utf-8")
        page, swapped = re.subn(r'(data-rule="L4".*?data-side="after"><template shadowrootmode="open">).*?(</template>)',
                                lambda m: m[1] + OLD_L4 + m[2], page, flags=re.S)
        self.assertEqual(1, swapped)
        found = measure(self.browser, page)
        self.assertTrue(any(x.startswith("L4@") and "column 2 is not aligned" in x for x in found), found)


if __name__ == "__main__":
    unittest.main()
