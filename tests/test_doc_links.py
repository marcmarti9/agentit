"""Relative links in Agentit's own Markdown must point at files that exist."""

from pathlib import Path
import re
import unittest
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\]\(([^)\s]+)\)")


class DocumentationLinkTests(unittest.TestCase):
    def test_relative_links_resolve(self):
        pages = [*ROOT.glob("*.md"), *(ROOT / "docs").rglob("*.md"), *(ROOT / "evals").rglob("*.md")]
        self.assertGreater(len(pages), 20)
        broken = []
        for page in pages:
            for target in LINK.findall(page.read_text(encoding="utf-8")):
                if re.match(r"[a-z][a-z0-9+.-]*:", target) or target.startswith("#"):
                    continue
                if not (page.parent / unquote(target.split("#", 1)[0])).exists():
                    broken.append(f"{page.relative_to(ROOT).as_posix()}: {target}")
        self.assertEqual([], broken)


if __name__ == "__main__":
    unittest.main()
