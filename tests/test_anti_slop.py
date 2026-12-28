"""The anti-slop skill: detector behaviour, examples and internal references."""
from __future__ import annotations

import contextlib
import http.client
import importlib.util
import io
import json
import re
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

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
        "text-action": ("a.html", '<a class="underline" href="/plan">Ver tu plan</a>'),
        "hype": ("a.html", "<p>Supercharge your workflow</p>"),
        "greeting": ("a.html", "<h1>Welcome back, Ana</h1>"),
        "dash": ("a.html", "<p>It is fast \u2014 and small</p>"),
        "transition-all": ("a.css", ".x { transition: all .2s; }"),
        "hover-scale": ("a.css", ".x:hover { transform: scale(1.05); }"),
        "bounce": ("a.css", ".x { transition: transform .2s cubic-bezier(.34, 1.56, .64, 1); }"),
        "arrow-button": ("a.html", "<button>Book now \u2192</button>"),
        "grid-background": ("a.css", ".hero { background-image: linear-gradient(#ddd 1px, transparent 1px), linear-gradient(90deg, #ddd 1px, transparent 1px); }"),
        "vague-error": ("a.html", "<p>Something went wrong.</p>"),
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
        "an underlined document": ("a.html", '<a class="underline" href="/c">Ver condiciones</a>'),
        "an underlined reference": ("a.html", '<p>Read <a class="underline" href="/m">the manual</a> first</p>'),
        "a link underlined on hover": ("a.html", '<a class="hover:underline" href="/p">Ver tu plan</a>'),
        "a spinner": ("a.css", ".busy { border: 3px solid #ddd; border-left-color: #0b6b5d; border-radius: 50%; }"),
        "a CSS triangle": ("a.css", ".tip { width: 0; height: 0; border-left: 6px solid #0b6b5d; }"),
        "a table column": ("a.css", ".prices td { border-right: 2px solid #0b6b5d; }"),
        "motion switched off": ("a.css", ".x { transition: 0s; }"),
        "a literal elevate": ("a.html", "<p>Elevate your ramp by 3 cm</p>"),
        "a literal unlock": ("a.html", "<p>Unlock the door before the visit</p>"),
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

    def test_arrows_on_buttons_only(self) -> None:
        for name, content in (("a.html", '<a class="btn" href="/q">Get a quote &rarr;</a>'),
                              ("a.html", '<button><span>Book now</span> <span aria-hidden="true">\u2192</span></button>'),
                              ("a.tsx", "<Button onClick={() => go()}>Book now <ArrowRight size={16} /></Button>"),
                              ("a.css", '.btn-next::after { content: " \\2192"; }')):
            with self.subTest(content):
                self.assertIn("arrow-button", names(name, content))
        for name, content in (("a.html", '<button aria-label="Next">\u2192</button>'),
                              ("a.html", '<button class="row">Yearly service \u2192</button>'),
                              ("a.html", '<a href="https-site">Parts at Alder \u2197</a>'),
                              ("a.html", "<button>Madrid \u2192 Lyon</button>"),
                              ("a.tsx", '<><Button aria-label="Next"><ArrowRight /></Button><Button>Save</Button></>'),
                              ("a.css", '.crumb::after { content: "\u2192"; }')):
            with self.subTest(content):
                self.assertNotIn("arrow-button", names(name, content))

    def test_grid_and_vague_error_leave_the_rest_alone(self) -> None:
        for css in (".rule { background: linear-gradient(#ddd 1px, transparent 1px); }",
                    ".fade { background: linear-gradient(90deg, #fff, transparent), linear-gradient(#fff, transparent); }"):
            with self.subTest(css):
                self.assertNotIn("grid-background", names("a.css", css))
        self.assertIn("vague-error", names("a.tsx", "toast('Algo ha ido mal')"))
        self.assertEqual(set(), names("a.ts", "console.error('Something went wrong', err); throw new Error('An error occurred');"))

    def test_spanish_wording(self) -> None:
        self.assertIn("button-label", names("a.html", "<button>Aceptar</button>"))
        self.assertIn("greeting", names("a.html", "<h1>\u00a1Bienvenido de nuevo, Marta!</h1>"))
        self.assertEqual(set(), names("a.html", "<button>Guardar cambios</button>"))

    def test_ordinary_code_does_not_hang(self) -> None:
        props = "".join(f" p{n}={{() => {{ go({n}) }}}}" for n in range(60))
        script = "const s = '<a';\n" + "if (x) { y() }\n" * 400
        long_word = "const d = '" + "a" * 200_000 + "';\n"
        for label, content in (("props", f"<Button{props}>Submit"), ("script", script), ("data", long_word)):
            with self.subTest(label):
                start = time.monotonic()
                self.assertNotIn("unread", names("a.tsx", content))
                self.assertLess(time.monotonic() - start, 8)
        self.assertIn("button-label", names("a.tsx", f"<Button{props}>Submit</Button>"))

    def test_a_slow_file_is_reported_and_the_rest_goes_on(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "a.css").write_text(".x { color: red; }\n" * 200_000, encoding="utf-8")
            (Path(folder) / "b.css").write_text(".x { border-left: 4px solid #f59e0b; }", encoding="utf-8")
            result = run("check", folder, "--json", "--timeout", "0.05")
        findings = [(x["file"], x["check"]) for x in json.loads(result.stdout)["findings"]]
        self.assertIn(("a.css", "unread"), findings)
        self.assertIn(("b.css", "side-border"), findings)
        self.assertEqual(1, result.returncode)

    def test_malformed_css_does_not_lose_the_report(self) -> None:
        css = (".a { transition: opacity .2s cubic-bezier(1.2.3, ., -, 1..); }\n:root { --page-bg: #fffaa; }\n"
               ".b { border-left: 4px solid #f59e0b; }")
        self.assertEqual({"side-border", "reduced-motion"}, names("a.css", css))
        self.assertIn("bounce", names("a.css", ".x { transition: opacity .2s cubic-bezier(.3, -.5, .6, 1.); }"))

    def test_other_encodings(self) -> None:
        css = ".b { border-left: 4px solid #f59e0b; }"
        cases = {"utf-16": (css.encode("utf-16"), {"side-border"}), "utf-8-sig": (css.encode("utf-8-sig"), {"side-border"}),
                 "utf-16 without a mark": (css.encode("utf-16-le"), {"unread"}), "binary": (b"\x00\x01\x02", {"unread"})}
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "a.css"
            for label, (content, expected) in cases.items():
                with self.subTest(label):
                    path.write_bytes(content)
                    result = run("check", str(path), "--json")
                    self.assertEqual(expected, {x["check"] for x in json.loads(result.stdout)["findings"]})
                    self.assertEqual(1, result.returncode)

    def test_ai_words_in_both_languages(self) -> None:
        for text in ("Elevate your repair business", "Ahora potencia tus ventas", "Gestiona y potencia tu negocio", "Una app que potencia tu taller", "Herramientas de vanguardia", "Potencia tus ventas", "Listo. Potencia tu taller", "Eleva tu negocio", "Ideas revolucionarias", "A gamechanger"):
            with self.subTest(text):
                self.assertEqual({"hype"}, names("a.html", f"<p>{text}</p>"))
        for text in ("A revolutionary tool", "Todo de forma fluida", "The Revolutionary War", "Elevate your store shelves",
                     "Museo de vanguardia", "El agua sale de forma fluida"):
            with self.subTest(text):
                self.assertEqual({"hype-maybe"}, names("a.html", f"<p>{text}</p>"))
        for text in ("Elige qué potencia tu casa necesita", "Con esta potencia tus placas rinden", "Potencia contratada: 4,6 kW", "La potencia de tu motor", "Desbloquea tu cuenta",
                     "Unlock your account", "Sube la potencia"):
            with self.subTest(text):
                self.assertEqual(set(), names("a.html", f"<p>{text}</p>"))

    def test_mixed_date_formats(self) -> None:
        self.assertEqual([("date-format", 2)], found("a.html", "<td>4 Jan 2027</td>\n<td>05/01/27</td>"))
        self.assertIn("date-format", names("a.html", "<td>Jan 4, 2027</td><td>2027-01-06</td>"))
        for label, content in (("one format", "<td>4 ene 2027</td><td>Lun 12 mayo</td><td>7 de enero</td>"),
                               ("machine values", '<time datetime="2027-01-04">4 Jan</time><input type="date" value="2027-01-04">'),
                               ("not dates", "<p>You may 3 times. Version 1/2. 5 marcas.</p><p>4 Jan</p>"),
                               ("not dates either", "<p>4 Jan 2027</p><p>1/2/34 piezas</p><p>May 5 people join?</p>")):
            with self.subTest(label):
                self.assertEqual(set(), names("a.html", content))
        self.assertEqual(set(), names("a.ts", "const d = '2027-01-04'; const l = 'Jan 4';"))

    def test_dates_with_dashes_and_dots(self) -> None:
        for written in ("11-03-27", "2027.03.12"):
            with self.subTest(written):
                self.assertEqual([("date-format", 2)], found("a.html", f"<td>9 Mar 2027</td>\n<td>{written}</td>"))
        references = ("Version 2027.03.12", "v2027.03.12", "2027.03.12.1", "Ref. 11-03-27", "SKU 10-05-12", "Pieza nº 11-03-27", "#11-03-27")
        for text in references:
            with self.subTest(text):
                self.assertEqual(set(), names("a.html", f"<p>4 Jan 2027</p><p>{text}</p>"))

    def test_dates_are_compared_within_one_language(self) -> None:
        self.assertEqual(set(), names("a.ts", "const t = {en:'Due Jan 4, 2027', es:'Vence el 4 ene 2027'};"))
        self.assertIn("date-format", names("a.ts", "const t = {en:'Due Jan 4, 2027', es:'Vence el 4 ene 2027', more:'Due 5 Jan 2027'};"))
        self.assertIn("date-format", names("a.ts", "const t = {es:'Vence el 4 ene 2027', x:'Alta 05/01/27'};"))

    def test_one_primary_button_at_a_time(self) -> None:
        save = '<Button variant="primary">Save</Button>'
        for label, content in (("ternary", f'const A = () => (editing ? {save} : <Button variant="primary">Create</Button>);'),
                               ("two components", f"function A() {{ return {save}; }}\nfunction B() {{ return {save}; }}"),
                               ("React dialog", f'<>{save}<Dialog open><Button variant="primary">Delete</Button></Dialog></>')):
            with self.subTest(label):
                self.assertNotIn("primary-buttons", names("a.tsx", content))
        for label, content in (("cn", "<><button className={cn('btn', 'primary')}>A</button><button className={cn('btn', 'primary')}>B</button></>"),
                               ("backticks", "<><button className={`btn primary`}>A</button><button className={`btn primary`}>B</button></>")):
            with self.subTest(label):
                self.assertIn("primary-buttons", names("a.tsx", content))

    def test_more_than_one_primary_button(self) -> None:
        two = '<button class="btn primary">Save</button>\n<button class="btn btn-primary">Send</button>'
        self.assertEqual([("primary-buttons", 2)], found("a.html", two))
        self.assertIn("primary-buttons", names("a.tsx", '<><Button variant="primary">Save</Button><Button variant="primary">Send</Button></>'))
        apart = '<button class="primary">Save</button><dialog><button class="primary">Delete quote</button></dialog>'
        self.assertEqual(set(), names("a.html", apart))
        self.assertEqual(set(), names("a.html", '<button class="primary">Save</button><p class="primary">x</p><button class="not-primary">No</button>'))

    def test_a_filler_name_is_only_a_warning(self) -> None:
        self.assertEqual({"sample-name"}, names("a.html", "<p>Acme Corp</p>"))

    def test_a_button_drawn_as_text(self) -> None:
        self.assertEqual({"text-action"}, names("a.css", ".btn-more { text-decoration: underline; }"))
        self.assertEqual(set(), names("a.css", ".btn:hover, a { text-decoration: underline; }"))
        self.assertEqual(set(), names("a.css", ".note a:not(.btn) { text-decoration: underline; }"))

    def test_tailwind_arbitrary_values_and_every_class_string(self) -> None:
        cases = {
            "glow": '<div className="shadow-[0_0_20px_rgba(139,92,246,0.5)]" />',
            "gradient": '<div className="bg-gradient-to-r from-[#8b5cf6] to-[#ec4899]" />',
            "transition-all": '<div className={cn("a", open && "transition-all")} />',
            "caps": '<div className={cn("a", { "uppercase tracking-wide": on })} />',
            "gradient-text": '<div className={`p-2 ${on ? "bg-clip-text" : ""}`} />',
        }
        for check, content in cases.items():
            with self.subTest(check):
                self.assertIn(check, names("a.tsx", content))
        second = 'cn("a", x && "bg-gradient-to-r from-blue-500 to-purple-500")'
        self.assertEqual([("gradient", 1)], found("a.tsx", f"<div className={{{second}}} />"))
        self.assertEqual(set(), names("a.tsx", '<i className={cn("a", kind === "italic" && "shadow-[0_1px_2px_#0002]")} />'))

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
        self.assertEqual(63, len(self.rules))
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
            self.assertNotRegex(text, r"https?://|@import|<link|src=(?![\"']data:)", path.name)

    def test_the_skill_passes_its_own_check(self) -> None:
        clean = run("check", str(SKILL / "examples" / "index.html"), "--strict")
        self.assertEqual(0, clean.returncode, clean.stdout)
        self.assertEqual(1, run("check", str(SKILL / "examples" / "index.html"), "--all").returncode)

    def test_the_reader_starts_by_reading_it_whole_and_looking_at_the_examples(self) -> None:
        sections = re.split(r"^## ", self.text, flags=re.M)
        self.assertTrue(sections[1].startswith("Before you start\n"), "it comes before everything else")
        for part in ("scripts/antislop.py start", "Read this file to the end", "every reference that fits the job",
                     "Open and look at every picture", "for each picture, the pair", "does not count", "the latest", "say it now, before starting"):
            with self.subTest(part):
                self.assertIn(part, sections[1])
        description = re.search(r"^description: (.*)$", self.text, re.M)[1]
        self.assertLess(description.index("look at its drawn examples before starting"), 120, "a cut description still says it")
        self.assertLessEqual(len(description), 1024)

    def test_it_ends_with_a_proof_for_each_rule(self) -> None:
        final = self.text.split("## Final check\n")[1]
        self.assertLess(final.index("one line for every rule that touches the work, with its proof"), final.index("\n1. "))
        self.assertIn("a rule without proof is not finished", final)

    def test_it_stays_short(self) -> None:
        self.assertLess(len(self.text), 16_000)

    def test_start_says_what_is_missing(self) -> None:
        spec = importlib.util.spec_from_file_location("antislop_start", SCRIPT)
        tool = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(tool)
        self.assertEqual({p.relative_to(SKILL).as_posix() for p in SKILL.rglob("*") if p.is_file() and "__pycache__" not in p.parts},
                         set(tool.own_files()))

        def start(other, pictures) -> tuple[int, str]:
            out = io.StringIO()
            with mock.patch.object(tool, "not_in_main", side_effect=other), mock.patch.object(tool, "browser", return_value="x"), \
                    mock.patch.object(tool, "draw", side_effect=pictures), contextlib.redirect_stdout(out), \
                    tempfile.TemporaryDirectory() as folder:
                return tool.start(folder), out.getvalue()

        code, text = start([[]], [{"examples-1.png": ["T1"]}])
        self.assertEqual(0, code)
        self.assertNotIn("Say this before you start", text)
        for path in (SKILL / "references").glob("*.md"):
            self.assertIn(f"references/{path.name}", text)
        for label, other, pictures, expected in (
                ("old copy", [["SKILL.md"]], [{}], "this copy is not the latest"),
                ("no network", OSError("offline"), [{}], "whether this copy is the latest"),
                ("cut reply", http.client.IncompleteRead(b""), [{}], "whether this copy is the latest"),
                ("no pictures", [[]], RuntimeError("no browser"), "the pictures of the examples")):
            with self.subTest(label):
                code, text = start(other, pictures)
                self.assertEqual(1, code)
                self.assertIn(expected, text.split("Say this before you start")[1])

    def test_every_source_is_recorded(self) -> None:
        records = json.loads((ROOT / "skills" / "ADAPTATION_SOURCES.json").read_text(encoding="utf-8"))["sources"]
        repos = {r["repo"] for r in records if "skills/anti-slop/SKILL.md" in r["targets"]}
        credits = (SKILL / "references" / "sources.md").read_text(encoding="utf-8")
        self.assertEqual(11, len(repos))
        for repo in repos:
            self.assertIn(repo.split("/")[1], credits)


if __name__ == "__main__":
    unittest.main()
