"""The anti-slop skill: detector behaviour, examples and internal references."""
from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "anti-slop"
SCRIPT = SKILL / "scripts" / "antislop.py"


def run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-X", "utf8", str(SCRIPT), *args],
                          capture_output=True, text=True, encoding="utf-8")


def found(name: str, content: str, *args: str) -> list[tuple[str, int]]:
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / name
        path.write_text(content, encoding="utf-8")
        data = json.loads(run("check", str(path), "--json", *args).stdout)
    items = data["findings"] if isinstance(data, dict) else data
    return [(item["check"], item["line"]) for item in items]


def names(name: str, content: str) -> set[str]:
    return {check for check, _ in found(name, content)}


class DetectorTests(unittest.TestCase):
    POSITIVE = {
        "side-border": ("a.css", ".alert { border-left: 4px solid #f59e0b; }"),
        "gradient": ("a.css", ".x { background: linear-gradient(90deg, #7c3aed, #2563eb); }"),
        "glow": ("a.css", ".x { box-shadow: 0 0 24px #7c3aed; }"),
        "emoji": ("a.html", "<a>\U0001F680 Start</a>"),
        "live-dot": ("a.css", ".dot { animation: pulse 1s infinite; }"),
        "caps": ("a.css", ".e { text-transform: uppercase; letter-spacing: .12em; }"),
        "separator": ("a.html", "<p>3 items \u00b7 Paid \u00b7 Tuesday</p>"),
        "button-label": ("a.html", "<button>Submit</button>"),
        "hype": ("a.html", "<p>Supercharge your workflow</p>"),
        "greeting": ("a.html", "<h1>Welcome back, Ana</h1>"),
        "dash": ("a.html", "<p>It is fast \u2014 and small</p>"),
        "transition-all": ("a.css", ".x { transition: all .2s; }"),
        "hover-scale": ("a.css", ".x:hover { transform: scale(1.05); }"),
        "bounce": ("a.css", ".x { transition: transform .2s cubic-bezier(.34, 1.56, .64, 1); }"),
    }
    NEGATIVE = {
        "a full hairline": ("a.css", ".alert { border: 1px solid #ddd; }"),
        "a positioned caret": ("a.css", ".tip::after { position: absolute; border-left: 6px solid #0b6b5d; }"),
        "a spread ring": ("a.css", ".x { box-shadow: 0 0 0 8px #0b6b5d; }"),
        "a neutral shadow": ("a.css", ".x { box-shadow: 0 4px 16px rgb(0 0 0 / .16); }"),
        "a skeleton": ("a.css", ".skeleton { animation: pulse 1s infinite; }\n@media (prefers-reduced-motion: reduce) { .skeleton { animation: none; } }"),
        "a modifier class and a flag": ("a.html", '<p class="card card--big">Use --strict</p>'),
        "a button that names the action": ("a.html", "<button>Send quote</button>"),
        "a CSS comment": ("a.css", "/* border-left: 4px solid red; */"),
        "a hyphenated word": ("a.html", "<p>A right-aligned column</p>"),
    }

    def test_each_sign_is_found(self) -> None:
        for check, (name, content) in self.POSITIVE.items():
            with self.subTest(check):
                self.assertIn(check, names(name, content))

    def test_legitimate_code_is_left_alone(self) -> None:
        for label, (name, content) in self.NEGATIVE.items():
            with self.subTest(label):
                self.assertEqual(set(), names(name, content))

    def test_spanish_wording(self) -> None:
        self.assertIn("button-label", names("a.html", "<button>Aceptar</button>"))
        self.assertIn("greeting", names("a.html", "<h1>\u00a1Bienvenido de nuevo, Marta!</h1>"))
        self.assertEqual(set(), names("a.html", "<button>Guardar cambios</button>"))

    def test_line_numbers(self) -> None:
        self.assertEqual([("side-border", 3)],
                         found("a.css", ".a { color: red; }\n\n.b { border-left: 4px solid #f59e0b; }"))

    def test_too_many_sizes(self) -> None:
        css = "".join(f".s{n} {{ font-size: {n}px; }}\n" for n in range(11, 20))
        self.assertIn("font-sizes", names("a.css", css))
        self.assertNotIn("font-sizes", {c for c, _ in found("a.css", css, "--max-sizes", "9")})

    def test_an_exception_needs_a_reason(self) -> None:
        rule = ".ai { background: linear-gradient(90deg, #7c3aed, #2563eb); }"
        self.assertEqual(set(), names("a.css", f"/* anti-slop-ignore gradient: reserved for AI output */\n{rule}"))
        self.assertIn("ignore", names("a.css", f"/* anti-slop-ignore gradient */\n{rule}"))
        self.assertIn("ignore", names("a.css", f"/* anti-slop-ignore gradints: typo */\n{rule}"))

    def test_an_exception_covers_only_its_check(self) -> None:
        css = "/* anti-slop-ignore glow: brand */\n.x { border-left: 4px solid #f59e0b; }"
        self.assertIn("side-border", names("a.css", css))

    def test_exit_codes(self) -> None:
        self.assertEqual(1, run("check", str(SKILL / "examples" / "screen-before.html")).returncode)
        self.assertEqual(0, run("check", str(SKILL / "examples" / "screen-after.html")).returncode)
        self.assertEqual(2, run("check", str(SKILL / "no-such-folder")).returncode)


class SkillTests(unittest.TestCase):
    def setUp(self) -> None:
        self.text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.rules = re.findall(r"^- \*\*([A-Z]\d+) ", self.text, re.M)
        self.page = (SKILL / "examples" / "index.html").read_text(encoding="utf-8")

    def test_rule_ids_are_unique(self) -> None:
        self.assertEqual(58, len(self.rules))
        self.assertEqual(len(self.rules), len(set(self.rules)))

    def test_references_point_to_real_rules_and_files(self) -> None:
        for path in SKILL.rglob("*.md"):
            text = path.read_text(encoding="utf-8")
            for rule in re.findall(r"\b([TSYLBMDP]\d{1,2})\b", text):
                self.assertIn(rule, self.rules, f"{path.name}: {rule}")
            for link in re.findall(r"\]\((?!https?:)([^)#]+)\)", text):
                self.assertTrue((path.parent / link).exists(), f"{path.name}: {link}")

    def test_detector_maps_to_real_rules(self) -> None:
        for line in run("list").stdout.splitlines():
            self.assertIn(line.split()[1], self.rules)

    def test_every_example_has_both_sides_and_a_rule(self) -> None:
        ids = [value.split("-")[0] for value in re.findall(r'data-rule="([^"]+)"', self.page)]
        self.assertGreaterEqual(len(set(ids)), 28)
        self.assertLessEqual(set(ids), set(self.rules))
        self.assertEqual(self.page.count('data-side="before"'), len(ids))
        self.assertEqual(self.page.count('data-side="after"'), len(ids))
        for rule in ids:
            result = run("example", rule)
            self.assertEqual(0, result.returncode, rule)
            self.assertIn("Before", result.stdout)
            self.assertIn("After", result.stdout)

    def test_examples_need_no_network(self) -> None:
        for path in (SKILL / "examples").glob("*.html"):
            text = path.read_text(encoding="utf-8")
            self.assertNotRegex(text, r"https?://|@import|<link|src=", path.name)

    def test_the_skill_passes_its_own_check(self) -> None:
        clean = run("check", str(SKILL / "examples" / "index.html"), "--strict")
        self.assertEqual(0, clean.returncode, clean.stdout)
        self.assertEqual(1, run("check", str(SKILL / "examples" / "index.html"), "--all").returncode)

    def test_every_source_is_recorded(self) -> None:
        records = json.loads((ROOT / "skills" / "ADAPTATION_SOURCES.json").read_text(encoding="utf-8"))["sources"]
        repos = {r["repo"] for r in records if "skills/anti-slop/SKILL.md" in r["targets"]}
        credits = (SKILL / "references" / "sources.md").read_text(encoding="utf-8")
        self.assertEqual(10, len(repos))
        for repo in repos:
            self.assertIn(repo.split("/")[1], credits)


if __name__ == "__main__":
    unittest.main()
