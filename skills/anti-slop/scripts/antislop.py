#!/usr/bin/env python3
"""Find the slop a machine can find, and print the before/after examples.

    python antislop.py check <file or folder>... [--strict] [--json] [--only a,b] [--skip a,b]
    python antislop.py example <rule id>          e.g. S1
    python antislop.py list

Reads files, writes nothing, needs only the Python standard library.
Exit code: 0 clean, 1 findings (errors; with --strict warnings too), 2 bad usage.

A deliberate exception is a comment in the source, with its reason:
    anti-slop-ignore gradient: the brand reserves this gradient for AI output
on the same line or the line above. `anti-slop-ignore-file <check>: <reason>` covers a file, and
`anti-slop-off: <reason>` ... `anti-slop-on` covers a block.
"""
from __future__ import annotations

import argparse
import bisect
import colorsys
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ERROR, WARN = "error", "warn"

# check -> (rule in SKILL.md, level, what to do)
CHECKS = {
    "side-border": ("S1", ERROR, "Coloured side border. Use an icon plus words, or a full hairline."),
    "gradient": ("S2", ERROR, "Gradient between hues. Use a flat colour."),
    "gradient-text": ("S2", ERROR, "Gradient text. Use one solid colour."),
    "glow": ("S2", ERROR, "Coloured glow. Remove it or use a small neutral shadow."),
    "glass": ("S2", WARN, "Backdrop blur. Keep it only where content really scrolls underneath."),
    "palette": ("S4", WARN, "Default generated palette. Take the colour from the product."),
    "emoji": ("S5", ERROR, "Emoji in the interface. Use an icon from the project's set, or words."),
    "live-dot": ("S7", WARN, "Endless pulse. Keep it only while something is really happening."),
    "caps": ("T5", ERROR, "Tracked capitals. Use sentence case."),
    "uppercase": ("T5", WARN, "Capitals by CSS. Use sentence case."),
    "numbering": ("T5", ERROR, "Zero-padded numbering as decoration. Remove it, or use a real list."),
    "separator": ("T6", ERROR, "Values joined with a separator. Give each its own place in the layout."),
    "button-label": ("T4", ERROR, "The label does not name the action. Say what happens."),
    "hype": ("T3", ERROR, "Sales language. Say what it does."),
    "claim": ("T7", WARN, "Unsupported-looking claim. Confirm the source or remove it."),
    "placeholder": ("T7", ERROR, "Placeholder content. Use plausible data from this product."),
    "greeting": ("T8", ERROR, "Greeting. Name the screen instead."),
    "exclamation": ("T8", WARN, "Exclamation mark. End the sentence plainly."),
    "reassurance": ("T1", ERROR, "Text that only reassures. Delete it, or state the fact."),
    "dash": ("T10", WARN, "Dash used as a connector. Use a full stop, comma or colon."),
    "italic": ("Y3", WARN, "Italics for emphasis. Use weight, size or position."),
    "font-sizes": ("Y1", WARN, "Too many font sizes."),
    "transition-all": ("M3", ERROR, "Animates every property. Name them."),
    "layout-motion": ("M3", WARN, "Animates layout. Use transform or opacity."),
    "bounce": ("M4", WARN, "Overshooting curve. Use an ease-out."),
    "hover-scale": ("M4", WARN, "Grows on hover. Change the colour or surface instead."),
    "reduced-motion": ("M5", WARN, "Motion without a prefers-reduced-motion rule in the scanned files."),
    "ignore": ("P1", ERROR, "An exception needs a known check and a reason: `anti-slop-ignore <check>: <why>`."),
}

CSS = {".css", ".scss", ".less", ".pcss"}
SCRIPT = {".js", ".jsx", ".ts", ".tsx", ".mjs"}
MARKUP = {".html", ".htm", ".vue", ".svelte", ".astro", ".php"}
SKIP_DIR = {"node_modules", "dist", "build", "out", "vendor", "coverage", ".git", ".next", "__pycache__"}
SKIP_FILE = re.compile(r"\.(test|spec|stories|min|d)\.[a-z]+$", re.I)

HUES = "red|orange|amber|yellow|lime|green|emerald|teal|cyan|sky|blue|indigo|violet|purple|fuchsia|pink|rose"
NEUTRAL_NAME = re.compile(r"gr[ae]y|gris|neutral|slate|zinc|stone|border|borde|line|linea|hair|muted|surface|fondo|"
                          r"backgr|\bbg|ink|tinta|text|white|black|blanco|negro|transparent|shadow|sombra|skeleton|raised", re.I)
MEANING_NAME = re.compile(r"accent|acento|primary|primari|brand|marca|success|exito|ok\b|warn|aviso|alert|danger|peligro|"
                          r"error|info|" + HUES + r"|rojo|verde|azul|ambar|naranja|morado|violeta", re.I)
NAMED = {"red": "ff0000", "blue": "0000ff", "green": "008000", "purple": "800080", "orange": "ffa500", "pink": "ffc0cb",
         "violet": "ee82ee", "indigo": "4b0082", "teal": "008080", "cyan": "00ffff", "magenta": "ff00ff", "yellow": "ffff00",
         "gold": "ffd700", "white": "ffffff", "black": "000000", "gray": "808080", "grey": "808080"}
COLOR = re.compile(r"#[0-9a-f]{3,8}\b|(?:rgb|hsl)a?\([^)]*\)|var\(\s*--[\w-]+|(?<![\w-])(?:" + "|".join(NAMED) + r")(?![\w-])", re.I)

EMOJI = re.compile("[\U0001F1E6-\U0001F1FF\U0001F300-\U0001FAFF\u231A\u231B\u23E9-\u23F3\u2600\u2601\u2614\u2615\u2648-\u2653"
                   "\u26A1\u26BD\u26C5\u26D4\u26EA\u2705\u2728\u274C\u274E\u2753-\u2755\u2757\u2764\u2795-\u2797\u2B50\u2B55]|[\u2190-\u2BFF]\uFE0F")

LABELS = {"submit", "ok", "okay", "yes", "click here", "learn more", "read more", "get started", "go", "let's go", "proceed",
          "aceptar", "enviar", "sí", "vale", "haz clic aquí", "pulsa aquí", "más información", "saber más", "leer más",
          "empezar", "comenzar", "empieza ya", "proceder", "confirm", "confirmar"}
HYPE = re.compile(
    r"\b(supercharge\w*|unleash\w*|unlock (?:the|your)|seamless(?:ly)?|effortless(?:ly)?|game[- ]chang\w+|revolutioni[sz]\w+|"
    r"next[- ]gen(?:eration)?|cutting[- ]edge|world[- ]class|blazing(?:ly)?[- ]fast|all[- ]in[- ]one|empower\w*|elevate your|"
    r"take \w+(?: \w+)? to the next level|the power of|ai[- ]powered|"
    r"revolucion(?:a|ario|aria)|sin esfuerzo|sin complicaciones|al siguiente nivel|desbloquea|todo en uno|todo-en-uno|"
    r"de última generación|potencia tu|impulsa tu|el poder de|a golpe de clic|solución integral|"
    r"experiencia (?:única|inigualable)|vanguardista|potenciad[oa] (?:por|con) ia)\b", re.I)
REASSURE = re.compile(
    r"\b(don['’]?t worry|no worries|rest assured|it['’]?s (?:that|super) (?:easy|simple)|we['’]?ve got you covered|"
    r"sit back|nothing to worry about|"
    r"no te preocupes|no se preocupe|tranquil[oa],|puedes estar tranquil[oa]|quédate tranquil[oa]|así de (?:fácil|simple|sencillo)|"
    r"es muy (?:fácil|sencillo)|nosotros nos encargamos|estás en buenas manos)", re.I)
GREETING = re.compile(r"^[\s¡]*(welcome back|good (?:morning|afternoon|evening)|hey there|bienvenid[oa] de nuevo|hola de nuevo|"
                      r"buen(?:os días|as tardes|as noches))\b", re.I)
PLACEHOLDER = re.compile(r"\b(lorem ipsum|john (?:doe|smith)|jane (?:doe|smith)|acme(?: \w+)?|user ?1|foo ?bar)\b", re.I)
CLAIM = re.compile(r"\b\d+(?:[.,]\d+)?x (?:faster|more|better|más)|\b\d+ veces más|\b\d{1,3}(?:[.,]\d{3})+\+|\+\d{1,3}(?:[.,]\d{3})+ "
                   r"(?:clientes|usuarios|empresas)|\b99[.,]9+ ?%|\b(?:trusted|loved) by\b|\bconfían en nosotros\b", re.I)


def rgb(value: str):
    """(r, g, b) in 0..1, or None when the value is a variable or cannot be read."""
    v = value.strip().lower()
    v = "#" + NAMED[v] if v in NAMED else v
    if v.startswith("#"):
        h = v[1:]
        h = "".join(c * 2 for c in h[:3]) if len(h) in (3, 4) else h[:6]
        return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)) if len(h) == 6 else None
    n = [float(x) for x in re.findall(r"-?\d*\.?\d+", v)]
    if v.startswith("rgb") and len(n) >= 3:
        return tuple(min(x / 255, 1) for x in n[:3])
    if v.startswith("hsl") and len(n) >= 3:
        r, g, b = colorsys.hls_to_rgb((n[0] % 360) / 360, n[2] / 100, n[1] / 100)
        return r, g, b
    return None


def hue(value: str):
    """Hue in degrees for a visible colour, "?" for a variable named after a meaning, None for a neutral."""
    if value.lower().startswith("var("):
        return "?" if MEANING_NAME.search(value) and not NEUTRAL_NAME.search(value) else None
    c = rgb(value)
    if not c or max(c) - min(c) < 0.14:
        return None
    return round(colorsys.rgb_to_hls(*c)[0] * 360)


def blank(text: str) -> str:
    return re.sub(r"[^\n]", " ", text)


def strip_comments(src: str, ext: str) -> str:
    """Blank out comments, keeping every offset."""
    if ext in MARKUP:
        src = re.sub(r"<!--.*?-->", lambda m: blank(m[0]), src, flags=re.S)
        if ext == ".php":
            return re.sub(r"/\*.*?\*/", lambda m: blank(m[0]), src, flags=re.S)

        def inner(m):
            return m[1] + strip_comments(m[3], ".css" if m[2].lower() == "style" else ".js") + m[4]
        return re.sub(r"(<(style|script)\b[^>]*>)(.*?)(</\2>)", inner, src, flags=re.S | re.I)
    if ext in CSS:
        return re.sub(r"/\*.*?\*/", lambda m: blank(m[0]), src, flags=re.S)
    out, i, n = [], 0, len(src)
    while i < n:
        c = src[i]
        if c in "'\"`":
            j = i + 1
            while j < n and src[j] != c and (c == "`" or src[j] != "\n"):
                j += 2 if src[j] == "\\" else 1
            j = min(j + 1, n)
            out.append(src[i:j])
        elif src.startswith("/*", i):
            j = src.find("*/", i + 2)
            j = n if j < 0 else j + 2
            out.append(blank(src[i:j]))
        elif src.startswith("//", i) and (i == 0 or src[i - 1] != ":"):
            j = src.find("\n", i)
            j = n if j < 0 else j
            out.append(blank(src[i:j]))
        else:
            j = i + 1
            out.append(c)
        i = j
    return "".join(out)


def ui_text(code: str, ext: str):
    """(offset, text, is_markup_text) for the words a person could read."""
    if ext in MARKUP:
        body = re.sub(r"<(style|script|title|code|pre)\b.*?</\1>", lambda m: blank(m[0]), code, flags=re.S | re.I)
        if ext == ".php":
            body = re.sub(r"<\?.*?(?:\?>|\Z)", lambda m: blank(m[0]), body, flags=re.S)
        for m in re.finditer(r">([^<>]+)<", body):
            yield m.start(1), m[1], True
        for m in re.finditer(r"\b(?:placeholder|aria-label|title|alt)=\"([^\"]+)\"", body):
            yield m.start(1), m[1], False
    elif ext in SCRIPT:
        for m in re.finditer(r"'((?:[^'\\\n]|\\.)*)'|\"((?:[^\"\\\n]|\\.)*)\"|`((?:[^`\\]|\\.)*)`", code):
            g = m.lastindex
            if g:
                yield m.start(g), m[g], False
        for m in re.finditer(r"(?<=[>}])([^<>{}=;]*[^\W\d_][^<>{}=;]*)(?=[<{])", code):
            yield m.start(1), m[1], True


def css_blocks(code: str, ext: str):
    """(offset, css text) for style sheets, <style>, style="" and CSS in script strings."""
    if ext in CSS:
        yield 0, code
    if ext in MARKUP:
        for m in re.finditer(r"<style\b[^>]*>(.*?)</style>", code, re.S | re.I):
            yield m.start(1), m[1]
        for m in re.finditer(r"\bstyle=\"([^\"]*)\"", code):
            yield m.start(1), m[1]
    if ext in SCRIPT:
        for m in re.finditer(r"style=\{\{(.*?)\}\}", code, re.S):
            yield m.start(1), re.sub(r"[A-Z]", lambda k: k[0], m[1])


class File:
    def __init__(self, path: Path, shown: str):
        self.path, self.shown, self.ext = path, shown, path.suffix.lower()
        self.raw = path.read_text(encoding="utf-8", errors="replace")
        self.code = strip_comments(self.raw, self.ext)
        self.starts = [0] + [m.end() for m in re.finditer("\n", self.raw)]
        self.found: list[tuple] = []
        self.allow_line, self.allow_file, self.off = defaultdict(set), set(), []
        self.directives()

    def line(self, pos: int) -> int:
        return bisect.bisect_right(self.starts, pos)

    def add(self, check: str, pos: int, excerpt: str):
        self.found.append((check, self.line(pos), " ".join(excerpt.split())[:90]))

    def directives(self):
        for m in re.finditer(r"anti-slop-(ignore-file|ignore|off|on)\b[ \t]*([\w, -]*?)[ \t]*(?::[ \t]*([^\n]*))?(?=\n|$|\*/|-->)", self.raw):
            kind, names, why = m[1], m[2], re.sub(r"(\*/|-->|\}).*$", "", m[3] or "").strip()
            at = self.line(m.start())
            if kind == "on":
                if self.off:
                    self.off[-1][1] = at
                continue
            checks = {c.strip() for c in names.split(",") if c.strip()}
            if not why or (kind != "off" and (not checks or checks - set(CHECKS))):
                self.add("ignore", m.start(), m[0])
            elif kind == "off":
                self.off.append([at, 10 ** 9])
            elif kind == "ignore-file":
                self.allow_file |= checks
            else:
                # Counts for its own line and the next line that holds code.
                nxt = at + 1
                lines = self.code.split("\n")
                while nxt <= len(lines) and not lines[nxt - 1].strip():
                    nxt += 1
                self.allow_line[at] |= checks
                self.allow_line[nxt] |= checks

    def allowed(self, check: str, line: int) -> bool:
        return check != "ignore" and (check in self.allow_file or check in self.allow_line[line]
                                      or any(a <= line <= b for a, b in self.off))


def rule_at(css: str, pos: int):
    """(selector, declarations) of the innermost rule around pos."""
    start = css.rfind("{", 0, pos)
    end = css.find("}", pos)
    if start < 0:
        return "", css
    head = max(css.rfind(c, 0, start) for c in "{};")
    return css[head + 1:start].strip(), css[start + 1:end if end >= 0 else len(css)]


def scan_css(f: File, base: int, css: str, totals):
    for m in re.finditer(r"(?<![\w-])(border-?(?:left|right|inline-start|inline-end)(?:-color)?)\s*:\s*['\"]?([^;}\n]+)", css, re.I):
        width = re.search(r"(\d*\.?\d+)(px|rem|em)", m[2])
        colours = COLOR.findall(m[2])
        selector, body = rule_at(css, m.start())
        thick = not width or float(width[1]) * (1 if width[2] == "px" else 16) >= 2
        # A quotation keeps its rule, and a positioned box is a caret or a connector, not a card.
        if thick and "blockquote" not in selector and not re.search(r"position\s*:\s*absolute", body) and any(hue(c) is not None for c in colours):
            f.add("side-border", base + m.start(), m[0])
    for m in re.finditer(r"inset\s+-?[2-9]px\s+0(?:px)?\s+0(?:px)?\s*(?:0(?:px)?\s+)?(" + COLOR.pattern + ")", css, re.I):
        if hue(m[1]) is not None:
            f.add("side-border", base + m.start(), m[0])

    for m in re.finditer(r"([\w-]+)\s*:\s*([^;{}]*?(?:linear|radial|conic)-gradient\([^;{}]*)", css, re.I):
        if "mask" in m[1].lower():
            continue
        hues = [h for h in (hue(c) for c in COLOR.findall(m[2])) if h is not None]
        known = sorted({h for h in hues if h != "?"})
        names = {c.lower() for c in re.findall(r"var\(\s*--[\w-]+", m[2]) if hue(c) == "?"}
        apart = any(min(abs(a - b), 360 - abs(a - b)) > 25 for a in known for b in known)
        if apart or any(235 <= h <= 330 for h in known) or len(names) > 1 or (names and known):
            f.add("gradient", base + m.start(), m[0])
    for m in re.finditer(r"background-clip\s*:\s*text|(?<=[\s{;'\"])backgroundClip\s*:\s*['\"]text", css, re.I):
        f.add("gradient-text", base + m.start(), m[0])
    for m in re.finditer(r"(?:box-?shadow|text-?shadow|filter)\s*:\s*([^;{}]+)", css, re.I):
        for g in re.finditer(r"(?:^|,|\()\s*['\"]?0(?:px)?\s+0(?:px)?\s+(\d+)px(?:\s+-?\d+(?:px)?)?\s+(" + COLOR.pattern + ")", m[1], re.I):
            if int(g[1]) >= 6 and hue(g[2]) is not None:
                f.add("glow", base + m.start(), m[0])
                break
    for m in re.finditer(r"backdrop-?filter\s*:\s*['\"]?blur", css, re.I):
        if css[max(0, m.start() - 8):m.start()].endswith("-webkit-"):
            continue
        f.add("glass", base + m.start(), m[0])
    for m in re.finditer(r"(?:(?:^|[}\s,])(?:html|body|:root)\s*\{[^}]*?background(?:-color)?|--[\w-]*(?:bg|background|paper|fondo|canvas|page)[\w-]*)"
                         r"\s*:\s*(#[0-9a-f]{3,6})\b", css, re.I):
        c = rgb(m[1])
        h, l, _ = colorsys.rgb_to_hls(*c)
        if 25 <= h * 360 <= 62 and l > 0.88 and max(c) - min(c) >= 0.03:
            f.add("palette", base + m.start(1), "cream page background " + m[1])
    for m in re.finditer(r"--[\w-]*(?:accent|primary|brand|acento|marca)[\w-]*\s*:\s*(#[0-9a-f]{3,6})\b", css, re.I):
        h = hue(m[1])
        if h is not None and 238 <= h <= 285:
            f.add("palette", base + m.start(1), "indigo or violet accent " + m[1])

    for m in re.finditer(r"\{([^{}]*)\}", css):
        up = re.search(r"text-transform\s*:\s*uppercase", m[1], re.I)
        if up:
            track = re.search(r"letter-spacing\s*:\s*(\d*\.?\d+)(em|px|rem)", m[1], re.I)
            wide = track and float(track[1]) >= (0.4 if track[2] == "px" else 0.03)
            f.add("caps" if wide else "uppercase", base + m.start(1) + up.start(), up[0] + ("; " + track[0] if wide else ""))
    for m in re.finditer(r"font-?style\s*:\s*['\"]?italic", css, re.I):
        f.add("italic", base + m.start(), m[0])

    for m in re.finditer(r"(?<![\w-])animation\s*:\s*([^;{}]+)", css, re.I):
        totals["motion"].append((f, base + m.start()))
        if re.search(r"\binfinite\b", m[1]) and re.search(r"pulse|ping|blink|glow|beat|breath|float|latid|parpade|flot", m[1], re.I) \
                and not re.search(r"skel|loading|cargando|shimmer", rule_at(css, m.start())[0], re.I):
            f.add("live-dot", base + m.start(), m[0])
    for m in re.finditer(r"(?<![\w-])transition(?:-property)?\s*:\s*([^;{}]+)", css, re.I):
        totals["motion"].append((f, base + m.start()))
        parts = [p.strip(" '\"").split(" ")[0] for p in re.sub(r"\([^)]*\)", "", m[1]).split(",")]
        if "all" in parts or re.match(r"^\.?\d", parts[0]):
            f.add("transition-all", base + m.start(), m[0])
        elif set(parts) & {"width", "height", "top", "left", "right", "bottom", "margin", "padding", "max-height"}:
            f.add("layout-motion", base + m.start(), m[0])
    for m in re.finditer(r"cubic-bezier\(\s*[\d.]+\s*,\s*(-?[\d.]+)\s*,\s*[\d.]+\s*,\s*(-?[\d.]+)\s*\)", css, re.I):
        if max(float(m[1]), float(m[2])) > 1.05 or min(float(m[1]), float(m[2])) < -0.05:
            f.add("bounce", base + m.start(), m[0])
    for m in re.finditer(r":hover[^{}]*\{[^{}]*?(?:transform\s*:[^;}]*scale\(\s*1\.\d+|(?<![\w-])scale\s*:\s*1\.\d+)", css, re.I):
        f.add("hover-scale", base + m.end() - 8, m[0][-40:])

    for m in re.finditer(r"(?<![\w-])font(?:-size|Size)?\s*:\s*['\"]?([^;{}\n]+)", css):
        whole = re.match(r"font\s*:", m[0])
        size = re.search(r"(?<![\w.-])(\d*\.?\d+)(px|rem)" if not whole else r"(?<![\w.-])(\d*\.?\d+)(px|rem)(?=\s*/|\s+[\w'\"-])", m[1])
        if size and "(" not in m[1][:size.start()]:
            px = float(size[1]) * (16 if size[2] == "rem" else 1)
            totals["sizes"][round(px, 1)].append((f, base + m.start()))


def scan_classes(f: File, code: str, totals):
    """Tailwind-style utility classes."""
    for m in re.finditer(r"(?:class(?:Name)?=|cn\(|clsx\(|cva\()\s*\{?\s*[\"'`]([^\"'`]+)[\"'`]", code):
        cls, at = m[1], m.start(1)
        words = set(cls.split())
        if re.search(r"(?<!\S)border-[lrse]-(?:[2-9]|\[\d+px\])(?!\S)", cls) and re.search(rf"(?<!\S)border(?:-[lrse])?-(?:{HUES})-\d", cls):
            f.add("side-border", at, cls)
        stops = re.findall(rf"(?<!\S)(?:from|via|to)-({HUES})-\d", cls)
        if len(set(stops)) > 1 or set(stops) & {"violet", "purple", "indigo", "fuchsia"}:
            f.add("gradient", at, cls)
        if "bg-clip-text" in words:
            f.add("gradient-text", at, cls)
        if re.search(rf"(?<!\S)(?:[\w-]+:)?(?:drop-)?shadow-(?:{HUES})-\d", cls):
            f.add("glow", at, cls)
        if re.search(r"(?<!\S)backdrop-blur", cls):
            f.add("glass", at, cls)
        if "uppercase" in words:
            f.add("caps" if re.search(r"(?<!\S)tracking-(?:wid|\[)", cls) else "uppercase", at, cls)
        if "italic" in words:
            f.add("italic", at, cls)
        if words & {"animate-pulse", "animate-ping", "animate-bounce"} and not re.search(r"skeleton|bg-(?:gray|muted|neutral|zinc|slate|stone)", cls):
            f.add("live-dot", at, cls)
        if "transition-all" in words:
            f.add("transition-all", at, cls)
        if re.search(r"(?<!\S)(?:group-)?hover:scale-1[01]", cls):
            f.add("hover-scale", at, cls)


def scan_text(f: File, code: str):
    for at, text, markup in ui_text(code, f.ext):
        t = text.strip()
        if not t:
            continue
        for m in EMOJI.finditer(text):
            f.add("emoji", at + m.start(), t)
            break
        lead = at + len(text) - len(text.lstrip())
        m = re.search(r"(?:^|\S)(?:\s|&nbsp;)+(?:·|•|&middot;|&bull;)(?:\s|&nbsp;|$)", text) or (
            re.search(r"[^\W_] \| [^\W_]", text) if markup and f.ext in MARKUP else None)
        if m or (not markup and re.fullmatch(r"\s*[·•]\s*", text) and text != t):
            f.add("separator", lead, t)
        if re.search(r"[^\W\d_][\w)%\"”»]*\s+[—–]\s+\S|[^\W\d_]—[^\W\d_]|\w\s*&mdash;\s*\w|[^\W\d_]\s+--\s+[^\W\d_]", text):
            f.add("dash", lead, t)
        if markup and re.match(r"^\(?0\d\)?(?:\s*[/.·—-].*)?$", t):
            f.add("numbering", lead, t)
        if " " not in t and not markup:
            continue
        for check, pattern in (("hype", HYPE), ("reassurance", REASSURE), ("placeholder", PLACEHOLDER), ("greeting", GREETING), ("claim", CLAIM)):
            m = pattern.search(text)
            if m:
                f.add(check, at + m.start(), t)
        if re.search(r"[^\W\d_][^\W_]*\s?!+$", t) and (markup or " " in t):
            f.add("exclamation", lead, t)
    if f.ext in SCRIPT | MARKUP:
        for m in re.finditer(r"<(button|a|Button|Link|\w*Button|\w*Boton)\b(?:[^<>]|=>|\{[^{}]*\})*>\s*([^<>{}]{1,40}?)\s*</\1>", code):
            if m[2].strip(" .!→>").lower() in LABELS:
                f.add("button-label", m.start(2), m[2])
        for m in re.finditer(r"<input\b[^>]*type=\"submit\"[^>]*value=\"([^\"]+)\"", code, re.I):
            if m[1].strip().lower() in LABELS:
                f.add("button-label", m.start(1), m[1])


def collect(paths):
    for p in paths:
        root = Path(p)
        if not root.exists():
            raise FileNotFoundError(p)
        if root.is_file():
            yield root, root.name
            continue
        for q in sorted(root.rglob("*")):
            rel = q.relative_to(root)
            if q.is_file() and q.suffix.lower() in CSS | SCRIPT | MARKUP and not SKIP_FILE.search(q.name) \
                    and not SKIP_DIR & set(rel.parts[:-1]):
                yield q, rel.as_posix()


def check(paths, max_sizes=7, honour_ignores=True):
    files, totals = [], {"sizes": defaultdict(list), "motion": []}
    reduced = False
    for path, shown in collect(paths):
        f = File(path, shown)
        files.append(f)
        reduced = reduced or bool(re.search(r"prefers-reduced-motion|useReducedMotion|motion-reduce:", f.code))
        for base, css in css_blocks(f.code, f.ext):
            scan_css(f, base, css, totals)
        if f.ext not in CSS:
            scan_classes(f, f.code, totals)
            scan_text(f, f.code)
    seen = [f for f in files]
    sizes = {}
    for px, places in totals["sizes"].items():
        kept = [(f, at) for f, at in places if not honour_ignores or not f.allowed("font-sizes", f.line(at))]
        if kept:
            sizes[px] = kept
    if len(sizes) > max_sizes:
        scale = ", ".join(f"{s:g}" for s in sorted(sizes))
        rare = sorted(sizes, key=lambda s: (len(sizes[s]), s))[:len(sizes) - max_sizes]
        for px in rare:
            f, at = sizes[px][0]
            f.add("font-sizes", at, f"{px:g}px, used {len(sizes[px])} times. {len(sizes)} sizes in all: {scale}")
    if totals["motion"] and not reduced:
        f, at = totals["motion"][0]
        f.add("reduced-motion", at, f"{len(totals['motion'])} animated declarations")
    result = []
    for f in seen:
        for name, line, excerpt in sorted(set(f.found), key=lambda x: (x[1], x[0])):
            if honour_ignores and f.allowed(name, line):
                continue
            rule, level, advice = CHECKS[name]
            result.append({"file": f.shown, "line": line, "level": level, "check": name, "rule": rule,
                           "advice": advice, "excerpt": excerpt})
    return len(files), result


def example(rule: str) -> str:
    page = (Path(__file__).resolve().parent.parent / "examples" / "index.html").read_text(encoding="utf-8")
    m = re.search(rf'<section\b[^>]*data-rule="{re.escape(rule.upper())}"[^>]*>(.*?)</section>', page, re.S)
    if not m:
        have = ", ".join(re.findall(r'data-rule="(\w+)"', page))
        raise KeyError(f"no example for {rule}. There are examples for: {have}")
    title = re.search(r"<h3[^>]*>(.*?)</h3>", m[1], re.S)[1]
    why = re.search(r"<p[^>]*>(.*?)</p>", m[1], re.S)[1]
    out = [f"{rule.upper()} {title}", why.strip()]
    for side, body in re.findall(r'data-side="(before|after)"[^>]*>\s*<template[^>]*>(.*?)</template>', m[1], re.S):
        lines = [x for x in body.strip("\n").split("\n")]
        cut = min((len(x) - len(x.lstrip()) for x in lines if x.strip()), default=0)
        out += ["", side.capitalize(), "\n".join(x[cut:] for x in lines).rstrip()]
    return "\n".join(out)


def main(argv=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check", help="scan files or folders")
    c.add_argument("paths", nargs="+")
    c.add_argument("--strict", action="store_true", help="warnings also fail")
    c.add_argument("--json", action="store_true")
    c.add_argument("--only", default="", help="comma-separated checks")
    c.add_argument("--skip", default="", help="comma-separated checks")
    c.add_argument("--max-sizes", type=int, default=7, help="font sizes allowed in the scanned files (default 7)")
    c.add_argument("--all", action="store_true", help="also show what an ignore comment covers")
    e = sub.add_parser("example", help="print one before/after pair")
    e.add_argument("rule")
    sub.add_parser("list", help="list the checks")
    a = ap.parse_args(argv)
    if a.cmd == "list":
        for name, (rule, level, advice) in CHECKS.items():
            print(f"{name:16}{rule:5}{level:7}{advice}")
        return 0
    if a.cmd == "example":
        try:
            print(example(a.rule))
        except KeyError as err:
            print(err.args[0], file=sys.stderr)
            return 2
        return 0
    only, skip = ({x.strip() for x in s.split(",") if x.strip()} for s in (a.only, a.skip))
    if (only | skip) - set(CHECKS):
        print("unknown check: " + ", ".join(sorted((only | skip) - set(CHECKS))), file=sys.stderr)
        return 2
    try:
        count, found = check(a.paths, a.max_sizes, not a.all)
    except FileNotFoundError as err:
        print(f"not found: {err}", file=sys.stderr)
        return 2
    found = [x for x in found if (not only or x["check"] in only) and x["check"] not in skip]
    errors = sum(x["level"] == ERROR for x in found)
    if a.json:
        print(json.dumps({"files": count, "errors": errors, "warnings": len(found) - errors, "findings": found}, ensure_ascii=False, indent=1))
    else:
        for x in found:
            print(f"{x['file']}:{x['line']}  {x['level']}  {x['check']} ({x['rule']})  {x['advice']}\n    {x['excerpt']}")
        print(f"{count} files, {errors} errors, {len(found) - errors} warnings")
    return 1 if errors or (a.strict and found) else 0


if __name__ == "__main__":
    raise SystemExit(main())
