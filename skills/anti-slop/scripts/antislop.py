#!/usr/bin/env python3
"""Start with the drawn examples in front of you, then find the slop a machine can find.

    python antislop.py start [--out <folder>]     which copy this is, what to read, and pictures of the examples
    python antislop.py check <file or folder>... [--strict] [--json] [--only a,b] [--skip a,b] [--brand]
                                          [--timeout 10]
    python antislop.py example <rule id>          e.g. S1
    python antislop.py tools                      which design programs are here and how to get the others; installs nothing
    python antislop.py list

Needs only the Python standard library. `start` draws the pictures with an installed Chrome, Chromium or Edge, without
opening a window (CHROME_BIN overrides), into a temporary folder, and asks GitHub which files main has. It ends with 1
if a picture is missing or the copy is not the one in main. `check` reads .md and .txt files
too when they are named one by one. The rest reads files and writes nothing. A file that takes longer than
--timeout seconds, or that is not text, is reported as `unread` and the rest goes on.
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
import hashlib
import html
import http.client
import json
import multiprocessing
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ERROR, WARN = "error", "warn"
SKILL = Path(__file__).resolve().parent.parent
MAIN = "https://api.github.com/repos/marcmarti9/anti-slop/git/trees/main:skills/anti-slop?recursive=1"
SHEET_WIDTH, SHEET_HEIGHT = 1600, 1500

# check -> (rule in SKILL.md, level, what to do)
CHECKS = {
    "side-border": ("S1", ERROR, "Coloured side border. Use an icon plus words, or a full hairline."),
    "gradient": ("S2", ERROR, "Gradient between hues. Use a flat colour."),
    "gradient-text": ("S2", ERROR, "Gradient text. Use one solid colour."),
    "glow": ("S2", ERROR, "Coloured glow. Remove it or use a small neutral shadow."),
    "glass": ("S2", WARN, "Backdrop blur. Keep it only where content really scrolls underneath."),
    "palette": ("S4", WARN, "A colour every model reaches for. Take it from the product, or write why it suits this one."),
    "emoji": ("S5", ERROR, "Emoji in the interface. Use an icon from the project's set, or words."),
    "live-dot": ("S7", WARN, "Endless pulse. Keep it only while something is really happening."),
    "caps": ("T5", ERROR, "Tracked capitals. Use sentence case."),
    "uppercase": ("T5", WARN, "Capitals by CSS. Use sentence case."),
    "numbering": ("T5", ERROR, "Zero-padded numbering as decoration. Remove it, or use a real list."),
    "separator": ("T6", ERROR, "Values joined with a separator. Give each its own place in the layout."),
    "button-label": ("T4", ERROR, "The label does not name the action. Say what happens."),
    "text-action": ("B9", WARN, "Action drawn as underlined text. Use a button, or a row that can be pressed."),
    "arrow-button": ("B9", WARN, "Arrow inside a button. Remove it; a link that leaves the site is underlined text."),
    "grid-background": ("S2", WARN, "Grid pattern behind the content. Remove it unless it measures something."),
    "marquee": ("M4", ERROR, "Text that scrolls by itself. Show it still."),
    "empty-image": ("S11", ERROR, "Image with no file. Use the real one or an honest gap."),
    "zoom": ("L8", ERROR, "Zoom turned off. People who need larger text cannot read the page."),
    "starter": ("T7", ERROR, "Left over from the starter project. Write this product's own."),
    "vague-error": ("T11", WARN, "Error that names no cause. Say what failed and what to do."),
    "hype": ("T3", ERROR, "Sales language. Say what it does."),
    "claim": ("T7", WARN, "Unsupported-looking claim. Confirm the source or remove it."),
    "placeholder": ("T7", ERROR, "Placeholder content. Use plausible data from this product."),
    "sample-name": ("T7", WARN, "Name often used as filler. Confirm it is real, or use a plausible one."),
    "greeting": ("T8", ERROR, "Greeting. Name the screen instead."),
    "exclamation": ("T8", WARN, "Exclamation mark. End the sentence plainly."),
    "reassurance": ("T1", ERROR, "Text that only reassures. Delete it, or state the fact."),
    "dash": ("T10", WARN, "Dash used as a connector. Use a full stop, comma or colon."),
    "hype-maybe": ("T3", WARN, "Often filler. Keep it only where it is meant literally."),
    "invisible": ("W8", ERROR, "Invisible character inside the text. Delete it."),
    "leftover": ("W8", WARN, "Usually left over from a chat with an assistant. Delete it."),
    "run-up": ("W3", WARN, "A run-up before the point. Start with the point."),
    "contrast": ("T9", WARN, "Not X but Y. Say what it is, unless it corrects a real mistake."),
    "bait": ("W9", WARN, "Bait for reactions. Ask for one thing, plainly."),
    "stock-words": ("W5", WARN, "Several stock words together. Say what happened instead."),
    "date-format": ("D5", WARN, "Another date format in the same file. Write every date one way."),
    "primary-buttons": ("B2", WARN, "More than one primary button. Keep one per view, the header included."),
    "italic": ("Y3", WARN, "Italics for emphasis. Use weight, size or position."),
    "font-sizes": ("Y1", WARN, "Too many font sizes."),
    "tiny-text": ("Y6", WARN, "Text under 12px. Make it larger, or remove it."),
    "tight-text": ("Y6", WARN, "Letters closer than -0.04em. Loosen them until they stop touching."),
    "justified": ("Y6", WARN, "Justified text leaves holes between words on a screen. Align it to the start."),
    "border-shadow": ("S3", WARN, "A border under a wide soft shadow. Keep one of the two."),
    "stripes": ("S2", WARN, "Striped background. Keep it only where the pattern means something."),
    "transition-all": ("M3", ERROR, "Animates every property. Name them."),
    "layout-motion": ("M3", WARN, "Animates layout. Use transform or opacity."),
    "bounce": ("M4", WARN, "Overshooting curve. Use an ease-out."),
    "hover-scale": ("M4", WARN, "Grows on hover. Change the colour or surface instead."),
    "reduced-motion": ("M5", WARN, "Motion without a prefers-reduced-motion rule in the scanned files."),
    "unread": ("P1", ERROR, "File not read, so nothing is known about it. Check it by eye."),
    "ignore": ("P1", ERROR, "An exception needs a known check and a reason: `anti-slop-ignore <check>: <why>`. A rule with no check, such as M3, takes an ordinary comment."),
}

# On a brand page these can be the style itself, so `check --brand` leaves them to the eye.
BRAND = {"gradient", "gradient-text", "glow", "glass", "palette", "live-dot", "grid-background", "italic", "bounce", "hover-scale"}

CSS = {".css", ".scss", ".less", ".pcss"}
SCRIPT = {".js", ".jsx", ".ts", ".tsx", ".mjs"}
MARKUP = {".html", ".htm", ".vue", ".svelte", ".astro", ".php"}
TEXT = {".md", ".mdx", ".txt"}  # read only when named, not when a folder is checked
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
# Underlined text is right for documents and references, wrong for "show more" and "see your plan".
MORE = re.compile(r"^(?:ver|mostrar|see|show|view)\b", re.I)
DOCUMENT = re.compile(r"condici|privaci|pol[ií]tica|legal|cookies|t[ée]rmin|terms|privacy|policy|ayuda|help|docs|documenta|gu[ií]a|guide|licen", re.I)
HYPE = re.compile(
    r"\b(supercharge\w*|unleash\w*|unlock (?:the|your) (?:\w+ )?(?:power|potential|growth|magic|future|value)|seamless(?:ly)?|effortless(?:ly)?|game[- ]?chang\w+|revolutioni[sz]\w+|"
    r"next[- ]gen(?:eration)?|cutting[- ]edge|world[- ]class|blazing(?:ly)?[- ]fast|all[- ]in[- ]one|empower\w*|elevate your (?:\w+ )?(?:business|brand|work|workflow|team|game|experience|style|life|productivity|content|payroll|sales|marketing)|"
    r"take \w+(?: \w+)? to the next level|the power of|ai[- ]powered|"
    r"revolucion(?:a|arios?|arias?)|sin esfuerzo|(?:tecnolog[ií]as?|herramientas?|soluci[oó]n(?:es)?|plataforma|software|funciones) de vanguardia|eleva tu (?:negocio|marca|taller|tienda|empresa|productividad|experiencia)|sin complicaciones|al siguiente nivel|desbloquea (?:\w+ ){0,3}(?:potencial|poder|crecimiento|posibilidades)|todo en uno|todo-en-uno|"
    r"de última generación|(?<!qué )(?<!la )(?<!de )(?<!su )(?<!una )(?<!esta )(?<!esa )(?<!con )(?<!en )(?<!más )(?<!menos )(?<!mucha )(?<!tanta )(?<!cuánta )(?<!misma )(?<!poca )(?<!alta )(?<!baja )(?<!máxima )(?<!mínima )(?<!nueva )(?<!mayor )(?<!menor )potencia tus?|impulsa tus?|el poder de|a golpe de clic|solución integral|"
    r"experiencia (?:única|inigualable)|vanguardista|potenciad[oa] (?:por|con) ia)\b", re.I)
# The same words are literal often enough (a war, a museum, running water, a shelf) to be only a warning.
HYPE_MAYBE = re.compile(r"\b(revolutionary|de vanguardia|de (?:forma|manera) fluida|streamlin(?:e|es|ed|ing)|enterprise[- ]grade|elevate your (?:\w+ )?(?:store|shop))\b", re.I)
REASSURE = re.compile(
    r"\b(don['’]?t worry|no worries|rest assured|it['’]?s (?:that|super) (?:easy|simple)|we['’]?ve got you covered|"
    r"sit back|nothing to worry about|"
    r"no te preocupes|no se preocupe|tranquil[oa],|puedes estar tranquil[oa]|quédate tranquil[oa]|así de (?:fácil|simple|sencillo)|"
    r"es muy (?:fácil|sencillo)|nosotros nos encargamos|estás en buenas manos)", re.I)
GREETING = re.compile(r"^[\s¡]*(welcome back|good (?:morning|afternoon|evening)|hey there|bienvenid[oa] de nuevo|hola de nuevo|"
                      r"buen(?:os días|as tardes|as noches))\b", re.I)
VAGUE = re.compile(r"\b(something went wrong|an (?:unexpected )?error (?:has )?occurred|algo (?:ha ido|ha salido|sali[oó]|fue) mal|"
                   r"(?:ha ocurrido|se ha producido|ocurri[oó]) un error(?: inesperado)?)\b", re.I)
# The same words in a log or a thrown error are not read by the person.
LOGGED = re.compile(r"(?:\b(?:console|log|logger)\.\w+|\b\w*Error)\(\s*[\"'`]?$")
ARROWS = "\u2192\u2794\u279c\u279d\u27f6\u2197"
# Joiners and direction marks belong to some languages, and a flag emoji ends in tag characters, so those stay.
INVISIBLE = re.compile("[\u200B\u2060\u2063\u180E]|(?<!^)\uFEFF|(?<![\U0001F3F4\U000E0020-\U000E007F])[\U000E0000-\U000E007F]")
LEFTOVER = re.compile(r"\b(?:great question[!.]|i hope this helps|let me know if you(?:['\u2019]d like| would like| want) (?:me to|a |any)|as an ai (?:language )?model|"
                      r"here(?:['\u2019]s| is) (?:the|a|your) (?:revised|rewritten|polished|improved) version|would you like me to (?:expand|go deeper|adjust)|"
                      r"(?:buena|gran|excelente) pregunta!|espero que (?:esto )?te (?:sirva|ayude|sea útil)|como modelo de lenguaje|aquí tienes (?:el|la|una?) (?:texto|versión)|"
                      r"¿quieres que (?:lo |la )?(?:amplíe|profundice|adapte|ajuste))", re.I)
RUN_UP = re.compile(r"\b(?:here['\u2019]?s the thing|let['\u2019]?s (?:dive in|face it)|in today['\u2019]?s (?:fast[- ]paced|digital|ever[- ])|it(?:['\u2019]s| is) worth noting that|"
                    r"when it comes to|in this (?:article|post|section),? (?:we|i|you)(?:['\u2019]ll| will)|cabe (?:destacar|señalar|mencionar) que|en el mundo actual|"
                    r"en la era digital|vale la pena (?:destacar|mencionar)|la verdad es que|en este (?:artículo|post|apartado),? (?:te |vamos|vas|veremos|hablaremos))", re.I)
CONTRAST = re.compile(r"\b(?:(?:it|this|that)(?:['\u2019]s| is) not (?:just|only|about)|(?:it|this|that) isn['\u2019]?t (?:just|only|about)|not just an? \w+[,.;] (?:but|it)|"
                      r"no (?:es|se trata) (?:solo|sólo|únicamente|simplemente)|más que (?:una?|un simple) \w+, (?:es|somos))|"
                      # "Not a tool. A platform." and "No forms. No calls. No waiting."
                      r"\bnot an? [\w -]{2,30}\. an? \w|(?:\b(?:no|sin) [\w -]{2,24}\.\s+){2}(?:no|sin) \w", re.I)
BAIT = re.compile(r"\b(?:follow (?:me |us )?for more|tag (?:someone|a friend) who|double tap if|stop scrolling|comment ['\"\u201c]?yes|"
                  r"s[ií]gu(?:e|enos|eme) para más|etiqueta a (?:alguien|un amigo|una amiga|quien)|deja de hacer scroll|dale a me gusta si|doble toque si)", re.I)
STOCK = re.compile(r"\b(crucial|robust|delv(?:e|es|ing)|tapestry|testament|vibrant|underscor(?:e|es|ing)|foster(?:s|ing)?|showcas(?:e|es|ing)|pivotal|leverag(?:e|es|ing)|"
                   r"meticulous(?:ly)?|multifaceted|holistic|intricate|robust[oa]s?|potenciar|fomentar|panorama|abordar|integral|holístic[oa]|ecosistema|sinergias?)\b", re.I)
PLACEHOLDER = re.compile(r"\b(lorem ipsum|john doe|jane doe|user ?1|foo ?bar)\b", re.I)
SAMPLE_NAME = re.compile(r"\b(acme|john smith|jane smith)\b", re.I)
CLAIM = re.compile(r"\b\d+(?:[.,]\d+)?x (?:faster|more|better|más)|\b\d+ veces más|\b\d{1,3}(?:[.,]\d{3})+\+|\+\d{1,3}(?:[.,]\d{3})+ "
                   r"(?:clientes|usuarios|empresas)|\b99[.,]9+ ?%|\b(?:trusted|loved) by\b|\bconfían en nosotros\b", re.I)


_EN = r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)(?:uary|ruary|ch|il|e|y|ust|t|tember|ober|ember)?"
_ES = r"(?:ene|feb|mar|abr|may|jun|jul|ago|sept?|oct|nov|dic|enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|octubre|noviembre|diciembre)"
# Ways of writing a date. Two of them in one file are reported; a weekday or a year does not count.
DATES = (("iso", re.compile(r"(?<![\w/-])(?:19|20)\d\d-[01]\d-[0-3]\d(?![\w/-])")),
         ("numeric", re.compile(r"(?<![\w/.])(?:\d\d/\d\d/\d\d|[0-3]?\d/[0-3]?\d/(?:19|20)\d\d)(?![\w/])")),
         ("ordinal", re.compile(rf"\b\d{{1,2}}(?:st|nd|rd|th) (?:of )?{_EN}\b")),
         # "May 5 people join?" is a question, not a date.
         ("month-day", re.compile(rf"\b(?!May \d{{1,2}} [a-z]){_EN}\.? [0-3]?\d(?![\w:])")),
         ("day-month", re.compile(rf"(?<![\w.,/])[0-3]?\d {_EN}\b")),
         ("day-month-es", re.compile(rf"(?<![\w.,/])[0-3]?\d (?i:(?:de )?{_ES}\b)")),
         # Day-month-year with dashes and year.month.day with dots; see REFERENCE for what is left alone.
         ("dashed", re.compile(r"(?<![\w./-])(?:0[1-9]|[12]\d|3[01])-(?:0[1-9]|1[0-2])-\d\d(?![\w/-]|\.\d)")),
         ("dotted", re.compile(r"(?<![\w./-])20\d\d\.(?:0[1-9]|1[0-2])\.(?:0[1-9]|[12]\d|3[01])(?![\w/-]|\.\d)")))
# Words before figures that make them a version or a reference, not a date.
REFERENCE = re.compile(r"(?:\b(?:ref(?:erencia|erence)?|sku|part|pieza|versi[oó]n|version|build|release|lote|batch|modelo|model|c[oó]digo|code|art)\b|#|n[º°])[\s.:#-]*$", re.I)
DATE_LANGUAGE = {"ordinal": "en", "month-day": "en", "day-month": "en", "day-month-es": "es"}

NUM = r"-?(?:\d+\.?\d*|\.\d+)"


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
    elif ext in TEXT:
        # Quotations, code, addresses and front matter are not the writer's prose.
        body = re.sub(r"\A---\n.*?\n---\n|^(```|~~~).*?^\1[^\n]*$|<!--.*?-->|^[ \t]*>[^\n]*$|`[^`\n]*`|\]\([^)\n]*\)|https?://\S+|^[ \t]*\|?[ \t:|-]+$",
                      lambda m: blank(m[0]), code, flags=re.S | re.M)
        for m in re.finditer(r"[^\n]+", body):
            yield m.start(), m[0], True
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


class Unread(Exception):
    """The file is not text we can read."""


def read(path: Path) -> str:
    data = path.read_bytes()
    wide = data.startswith((b"\xff\xfe", b"\xfe\xff"))
    text = data.decode("utf-16" if wide else "utf-8-sig", errors="replace")
    if "\0" in text:
        raise Unread("binary, or an encoding other than UTF-8 and UTF-16")
    return text.replace("\r\n", "\n").replace("\r", "\n")


class File:
    def __init__(self, path: Path, shown: str):
        self.path, self.shown, self.ext = path, shown, path.suffix.lower()
        self.raw = read(path)
        self.code = strip_comments(self.raw, self.ext)
        self.starts = [0] + [m.end() for m in re.finditer("\n", self.raw)]
        self.found: list[tuple] = []
        self.sizes: list[tuple] = []
        self.motion: list[int] = []
        self.dates: list[tuple] = []
        self.primaries: list[tuple] = []
        self.reduced = bool(re.search(r"prefers-reduced-motion|useReducedMotion|motion-reduce:", self.code))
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


def not_a_card(selector: str, body: str) -> bool:
    """A quotation, a caret, a CSS triangle, a spinner or a table cell may colour one side."""
    return bool(re.search(r"blockquote|spin|loader|loading|(?<![\w.#-])(?:td|th)(?![\w-])", selector, re.I)
                or re.search(r"position\s*:\s*absolute|border-?radius\s*:\s*['\"]?50%", body, re.I)
                or all(re.search(rf"(?<![\w-]){side}\s*:\s*['\"]?0(?![.\d])", body) for side in ("width", "height")))


def scan_css(f: File, base: int, css: str):
    for m in re.finditer(r"(?<![\w-])(border-?(?:left|right|inline-start|inline-end)(?:-color)?)\s*:\s*['\"]?([^;}\n]+)", css, re.I):
        width = re.search(r"(\d*\.?\d+)(px|rem|em)", m[2])
        colours = COLOR.findall(m[2])
        selector, body = rule_at(css, m.start())
        thick = not width or float(width[1]) * (1 if width[2] == "px" else 16) >= 2
        if thick and not not_a_card(selector, body) and any(hue(c) is not None for c in colours):
            f.add("side-border", base + m.start(), m[0])
    for m in re.finditer(r"inset\s+-?[2-9]px\s+0(?:px)?\s+0(?:px)?\s*(?:0(?:px)?\s+)?(" + COLOR.pattern + ")", css, re.I):
        if hue(m[1]) is not None:
            f.add("side-border", base + m.start(), m[0])

    for m in re.finditer(r"(?<![\w-])([\w-]+)\s*:\s*([^;{}]*?(?:linear|radial|conic)-gradient\([^;{}]*)", css, re.I):
        if "mask" in m[1].lower():
            continue
        hues = [h for h in (hue(c) for c in COLOR.findall(m[2])) if h is not None]
        known = sorted({h for h in hues if h != "?"})
        names = {c.lower() for c in re.findall(r"var\(\s*--[\w-]+", m[2]) if hue(c) == "?"}
        apart = any(min(abs(a - b), 360 - abs(a - b)) > 25 for a in known for b in known)
        if apart or any(235 <= h <= 330 for h in known) or len(names) > 1 or (names and known):
            f.add("gradient", base + m.start(), m[0])
        elif hues and "radial-gradient" in m[2].lower() and re.search(r"transparent|,\s*0?\.?0\s*\)|/\s*0%?\s*\)", m[2]):
            f.add("glow", base + m.start(), m[0])
        if "repeating-" in m[2].lower():
            f.add("stripes", base + m.start(), m[0])
    for m in re.finditer(r"(?<![\w-])background(?:-?image)?\s*:\s*([^;{}]+)", css, re.I):
        # Two sets of one-pixel lines, one of them turned a quarter.
        if len(re.findall(r"linear-gradient\(", m[1])) > 1 and "transparent" in m[1] \
                and re.search(r"(?<![\d.])1px", m[1]) and re.search(r"(?<!\d)(?:90|270)deg|to (?:right|left)", m[1]):
            f.add("grid-background", base + m.start(), m[0])
    for m in re.finditer(r"(?<![\w-])content\s*:\s*['\"](?:\s|\\a0 ?)*(?:[" + ARROWS + r"]|\\(?:2192|2794|279c|279d|27f6|2197))", css, re.I):
        if re.search(r"(?<![a-z])(?:button|btn|boton|cta)", rule_at(css, m.start())[0], re.I):
            f.add("arrow-button", base + m.start(), m[0])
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
        if not c:
            continue
        h, l, _ = colorsys.rgb_to_hls(*c)
        if 25 <= h * 360 <= 62 and l > 0.88 and max(c) - min(c) >= 0.03:
            f.add("palette", base + m.start(1), "cream page background " + m[1])
    for m in re.finditer(r"--[\w-]*(?:accent|primary|brand|acento|marca)[\w-]*\s*:\s*(#[0-9a-f]{3,6})\b", css, re.I):
        h = hue(m[1])
        if not isinstance(h, int):
            continue
        family = "indigo or violet" if 238 <= h <= 320 else "terracotta or orange" if 8 <= h <= 38 else None
        if family:
            f.add("palette", base + m.start(1), f"{family} accent {m[1]}")

    for m in re.finditer(r"\{([^{}]*)\}", css):
        up = re.search(r"text-transform\s*:\s*uppercase", m[1], re.I)
        if up:
            track = re.search(r"letter-spacing\s*:\s*(\d*\.?\d+)(em|px|rem)", m[1], re.I)
            wide = track and float(track[1]) >= (0.4 if track[2] == "px" else 0.03)
            f.add("caps" if wide else "uppercase", base + m.start(1) + up.start(), up[0] + ("; " + track[0] if wide else ""))
        # A menu or a dialog floats, so there the shadow has a job.
        soft = re.search(r"(?<![\w-])box-shadow\s*:[^;]*?0(?:px)?\s+\d+px\s+(\d+)px", m[1], re.I)
        if soft and int(soft[1]) >= 20 and re.search(r"(?<![\w-])border\s*:\s*1px\s+solid", m[1], re.I) and not re.search(
                r"menu|dialog|modal|popover|tooltip|toast|dropdown|sheet|drawer|float|drag", rule_at(css, m.start(1))[0], re.I):
            f.add("border-shadow", base + m.start(1) + soft.start(), soft[0])
    for m in re.finditer(r"letter-?spacing\s*:\s*['\"]?-(\d*\.?\d+)em", css, re.I):
        if float(m[1]) > 0.04:
            f.add("tight-text", base + m.start(), m[0])
    for m in re.finditer(r"text-?align\s*:\s*['\"]?justify", css, re.I):
        f.add("justified", base + m.start(), m[0])
    for m in re.finditer(r"text-decoration(?:-line)?\s*:\s*underline", css, re.I):
        selector = re.sub(r":not\([^)]*\)", "", rule_at(css, m.start())[0])
        if re.search(r"(?<![a-z])(?:button|btn|boton)", selector, re.I) and ":hover" not in selector:
            f.add("text-action", base + m.start(), selector + " " + m[0])
    for m in re.finditer(r"font-?style\s*:\s*['\"]?italic", css, re.I):
        f.add("italic", base + m.start(), m[0])

    for m in re.finditer(r"(?<![\w-])animation\s*:\s*([^;{}]+)", css, re.I):
        f.motion.append(base + m.start())
        if re.search(r"\binfinite\b", m[1]) and re.search(r"pulse|ping|blink|glow|beat|breath|float|latid|parpade|flot", m[1], re.I) \
                and not re.search(r"skel|loading|cargando|shimmer", rule_at(css, m.start())[0], re.I):
            f.add("live-dot", base + m.start(), m[0])
    for m in re.finditer(r"(?<![\w-])transition(?:-property)?\s*:\s*([^;{}]+)", css, re.I):
        times = re.findall(r"(?<![\w.])(\d*\.?\d+)m?s\b", m[1])
        if times and not any(float(t) for t in times):
            continue
        f.motion.append(base + m.start())
        parts = [p.strip(" '\"").split(" ")[0] for p in re.sub(r"\([^)]*\)", "", m[1]).split(",")]
        if "all" in parts or re.match(r"^\.?\d", parts[0]):
            f.add("transition-all", base + m.start(), m[0])
        elif set(parts) & {"width", "height", "top", "left", "right", "bottom", "margin", "padding", "max-height"}:
            f.add("layout-motion", base + m.start(), m[0])
    for m in re.finditer(rf"cubic-bezier\(\s*{NUM}\s*,\s*({NUM})\s*,\s*{NUM}\s*,\s*({NUM})\s*\)", css, re.I):
        if max(float(m[1]), float(m[2])) > 1.05 or min(float(m[1]), float(m[2])) < -0.05:
            f.add("bounce", base + m.start(), m[0])
    for m in re.finditer(r":hover[^{}]*\{[^{}]*?(?:transform\s*:[^;}]*scale\(\s*1\.\d+|(?<![\w-])scale\s*:\s*1\.\d+)", css, re.I):
        f.add("hover-scale", base + m.end() - 8, m[0][-40:])

    for m in re.finditer(r"(?<![\w-])font(?:-size|Size)?\s*:\s*['\"]?([^;{}\n]+)", css):
        whole = re.match(r"font\s*:", m[0])
        size = re.search(r"(?<![\w.-])(\d*\.?\d+)(px|rem)" if not whole else r"(?<![\w.-])(\d*\.?\d+)(px|rem)(?=\s*/|\s+[\w'\"-])", m[1])
        if size and "(" not in m[1][:size.start()]:
            px = float(size[1]) * (16 if size[2] == "rem" else 1)
            f.sizes.append((round(px, 1), base + m.start()))
            if 0 < px < 12:
                f.add("tiny-text", base + m.start(), m[0])


def class_strings(code: str):
    """(offset, classes) for every string in class="", className={...}, cn(...), clsx(...) and cva(...)."""
    seen = set()
    for m in re.finditer(r"(?:\bclass(?:Name)?=|\b(?:cn|clsx|cva|twMerge)(?=\())\s*", code):
        i, depth, last = m.end(), 0, min(len(code), m.end() + 8000)
        while i < last:
            c = code[i]
            if c in "\"'`":
                j = i + 1
                while j < last and code[j] != c:
                    j += 2 if code[j] == "\\" else 1
                # A string that is compared (variant === "italic") is a value, not a class.
                if i not in seen and not re.search(r"[=!]=\s*$", code[max(0, i - 6):i]):
                    seen.add(i)
                    yield i + 1, re.sub(r"[\"'`${}]", " ", code[i + 1:j])
                i = j
            elif c in "({[":
                depth += 1
            elif c in ")}]":
                depth -= 1
            if depth <= 0:
                break
            i += 1


def scan_classes(f: File, code: str):
    """Tailwind-style utility classes."""
    for at, cls in class_strings(code):
        # Arbitrary values are CSS with underscores for spaces.
        for m in re.finditer(r"(?<!\S)(?:[\w-]+:)*(bg|(?:text-|drop-)?shadow)-\[([^\]\s]+)\]", cls):
            scan_css(f, at + m.start(), ("background: " if m[1] == "bg" else "box-shadow: ") + m[2].replace("_", " "))
        words = set(cls.split())
        small = re.search(r"(?<!\S)text-\[(\d*\.?\d+)px\]", cls)
        if small and float(small[1]) < 12:
            f.add("tiny-text", at, cls)
        if "text-justify" in words:
            f.add("justified", at, cls)
        if not words & {"animate-spin", "rounded-full"} and re.search(r"(?<!\S)border-[lrse]-(?:[2-9]|\[\d+px\])(?!\S)", cls) and (
                re.search(rf"(?<!\S)border(?:-[lrse])?-(?:{HUES})-\d", cls)
                or any(hue(c) is not None for c in re.findall(r"(?<!\S)border(?:-[lrse])?-\[(#[^\]\s]+)\]", cls))):
            f.add("side-border", at, cls)
        stops = re.findall(rf"(?<!\S)(?:from|via|to)-({HUES})-\d", cls)
        exact = {h for h in map(hue, re.findall(r"(?<!\S)(?:from|via|to)-\[([^\]\s]+)\]", cls)) if isinstance(h, int)}
        apart = any(min(abs(a - b), 360 - abs(a - b)) > 25 for a in exact for b in exact)
        if len(set(stops)) > 1 or set(stops) & {"violet", "purple", "indigo", "fuchsia"} or apart \
                or any(235 <= h <= 330 for h in exact) or (stops and exact):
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
        if re.search(r"[—–]|&mdash;|--", text) and re.search(r"[^\W\d_][\w)%\"”»]*\s+[—–]\s+\S|[^\W\d_]—[^\W\d_]|\w\s*&mdash;\s*\w|[^\W\d_]\s+--\s+[^\W\d_]", text):
            f.add("dash", lead, t)
        if markup and re.match(r"^\(?0\d\)?(?:\s*[/.·—-].*)?$", t) and not any(dict(DATES)[s].search(t) for s in ("numeric", "dashed")):
            f.add("numbering", lead, t)
        if " " not in t and not markup:
            continue
        for style, pattern in DATES:
            m = pattern.search(text)
            if m and not (style in ("dashed", "dotted") and REFERENCE.search(text[:m.start()])):
                f.dates.append((at + m.start(), style, m[0]))
        for check, pattern in (("hype", HYPE), ("reassurance", REASSURE), ("hype-maybe", HYPE_MAYBE), ("placeholder", PLACEHOLDER), ("sample-name", SAMPLE_NAME), ("greeting", GREETING), ("claim", CLAIM), ("vague-error", VAGUE),
                               ("invisible", INVISIBLE), ("leftover", LEFTOVER), ("run-up", RUN_UP), ("contrast", CONTRAST), ("bait", BAIT)):
            m = pattern.search(text)
            if m and check == "vague-error" and LOGGED.search(code[max(0, at - 40):at]):
                continue
            if m and not (check == "hype-maybe" and HYPE.search(text)):
                f.add(check, at + m.start(), t)
        if t.endswith("!") and re.search(r"[^\W_]\s?!+$", t) and (markup or " " in t):
            f.add("exclamation", lead, t)
    if f.ext in TEXT:
        used: dict[str, int] = {}
        for at, text, _ in ui_text(code, f.ext):
            for m in STOCK.finditer(text):
                used.setdefault(m[0].lower(), at + m.start())
        if len(used) > 2:
            f.add("stock-words", min(used.values()), ", ".join(used))
    if f.ext in SCRIPT | MARKUP:
        scan_primary(f, code)
        for m in re.finditer(r"user-?scalable\s*[=:]\s*[\"']?(?:no|0|false)\b|maximum-?scale\s*[=:]\s*[\"']?1(?:\.0)?(?![\d.])", code, re.I):
            f.add("zoom", m.start(), m[0])
        for m in re.finditer(r"Create Next App|Generated by create next app|Vite \+ (?:React|Vue|Svelte)(?: \+ TS)?|Built with (?:v0|Lovable|Bolt)\b", code):
            f.add("starter", m.start(), m[0])
        for m in re.finditer(r"<marquee\b", code, re.I):
            f.add("marquee", m.start(), m[0])
        for m in re.finditer(r"<img\b(?![^>]*srcset)[^>]*?\ssrc=(?:\"\s*\"|'\s*'|\"#\")", code, re.I):
            f.add("empty-image", m.start(), m[0][:60])
        for m in re.finditer(r"<(button|a|Button|Link|\w*Button|\w*Boton)\b((?:[^<>{}]|=>|\{(?:[^{}]|\{[^{}]*\})*\})*)>\s*([^<>{}]{1,40}?)\s*</\1>", code):
            if m[3].strip(" .!→>").lower() in LABELS:
                f.add("button-label", m.start(3), m[3])
            drawn = re.search(r"(?<![\w:-])underline(?![\w-])", m[2])
            if drawn and (m[1].lower() not in ("a", "link") or MORE.match(m[3])) and not DOCUMENT.search(m[3]):
                f.add("text-action", m.start(3), m[3])
        scan_arrows(f, code)
        for m in re.finditer(r"<input\b[^>]*type=\"submit\"[^>]*value=\"([^\"]+)\"", code, re.I):
            if m[1].strip().lower() in LABELS:
                f.add("button-label", m.start(1), m[1])


def scan_arrows(f: File, code: str):
    """Words followed by an arrow inside a button, or a link dressed as one. Rows and icon-only buttons keep theirs."""
    tag = r"<(button|a|Button|Link|\w*Button|\w*Boton)\b((?:[^<>{}]|=>|\{(?:[^{}]|\{[^{}]*\})*\})*)>"
    for m in re.finditer(tag, code):
        name, attrs = m[1], m[2]
        if attrs.endswith("/") or re.search(r"(?<![\w])row(?![\w])", attrs, re.I):
            continue
        if name in ("a", "Link") and not re.search(r"class(?:Name)?=[^>]*(?<![a-z])(?:btn|button)", attrs, re.I):
            continue
        end = code.find(f"</{name}>", m.end(), m.end() + 300)
        if end < 0:
            continue
        inner = re.sub(r"<(?:ArrowRight|ArrowUpRight|MoveRight)(?:Icon)?\b[^<>]*/>", "\u2192", code[m.end():end])
        words = re.sub(r"<[^<>]*>", " ", inner).replace("&rarr;", "\u2192").strip()
        if re.search(r"[^\W\d_]", words.replace("&nbsp;", " ")) and words[-1] in ARROWS:
            f.add("arrow-button", m.start(), words)


def scan_primary(f: File, code: str):
    """Primary buttons, numbered by view. A dialog or a template starts another, as near to "one view" as a file shows."""
    boundary = r"</?(?:dialog|template|\w*(?:Dialog|Modal|Drawer|Sheet))(?=[\s/>])"
    if f.ext in SCRIPT:
        # Each component is a view of its own.
        boundary += r"|\bfunction\s+[A-Z]\w*|\bconst\s+[A-Z]\w*\s*=\s*(?:\(|async\b|function\b|memo\b|forwardRef\b)"
    tag = rf"({boundary})|<(?:button|a|input|Button|Link|\w*Button|\w*Boton)\b(?:[^<>{{}}]|=>|\{{(?:[^{{}}]|\{{[^{{}}]*\}})*\}})*>"
    named = r"(?:(?:btn|button)(?:-|--))?primary"
    primary = (rf"\b(?:class(?:Name)?=[\"'](?:[^\"']*\s)?{named}(?=[\s\"'])|variant=[\"']primary[\"']"
               # cn('btn', 'primary') and backticks; a condition inside makes it one button that changes, not a second one.
               rf"|class(?:Name)?=\{{[^{{}}?&]*[\"'`](?:[^\"'`{{}}?&]*\s)?{named}(?=[\s\"'`]))")
    view, last = 0, 0
    for m in re.finditer(tag, code):
        if m[1]:
            view += 1
        elif re.search(primary, m[0]):
            # The other branch of a ternary is shown instead of the first, never beside it.
            if not (last and re.search(r"(?:</\w+>|/>)\s*\)?\s*:\s*\(?\s*$", code[last:m.start()])):
                f.primaries.append((m.start(), view, m[0]))
            last = m.end()


def add_repeats(f: File, honour_ignores: bool):
    """Checks that compare places in one file, so an exempt place must not count against the rest."""
    def kept(name, items):
        return [x for x in items if not honour_ignores or not f.allowed(name, f.line(x[0]))]

    dates = kept("date-format", f.dates)
    languages = {DATE_LANGUAGE.get(style) for _, style, _ in dates}
    odd: dict[int, str] = {}
    # A date in figures belongs to every language of the file.
    for language in (languages - {None}) or {None}:
        first: dict[str, tuple] = {}
        for at, style, written in dates:
            if DATE_LANGUAGE.get(style) in (language, None):
                first.setdefault(style, (at, written))
        if len(first) > 1:
            (_, other), *rest = sorted(first.values())
            for at, written in rest:
                odd.setdefault(at, f"{written}, and also {other}")
    for at, message in sorted(odd.items()):
        f.add("date-format", at, message)
    views = set()
    for at, view, tag in kept("primary-buttons", f.primaries):
        if view in views:
            f.add("primary-buttons", at, tag)
        views.add(view)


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


def scan(path: Path, shown: str) -> File:
    f = File(path, shown)
    for base, css in css_blocks(f.code, f.ext):
        scan_css(f, base, css)
    if f.ext not in CSS:
        if f.ext not in TEXT:
            scan_classes(f, f.code)
        scan_text(f, f.code)
    return f


def serve(pipe):
    """Child process: scan what arrives. A failure is an answer too."""
    pipe.send("ready")
    while True:
        try:
            job = pipe.recv()
        except EOFError:
            return
        try:
            pipe.send(scan(*job))
        except Exception as err:  # reported as `unread`, never swallowed
            pipe.send(str(err) if isinstance(err, Unread) else f"{type(err).__name__}: {err}")


class Scanner:
    """Scans in a child process, because a running regular expression can only be stopped from outside."""

    def __init__(self, timeout: float):
        self.timeout, self.child, self.pipe = timeout, None, None

    def start(self):
        ctx = multiprocessing.get_context("spawn")
        self.pipe, other = ctx.Pipe()
        self.child = ctx.Process(target=serve, args=(other,), daemon=True)
        self.child.start()
        other.close()
        if not self.pipe.poll(60):
            raise RuntimeError("the scanner did not start")
        self.pipe.recv()

    def stop(self):
        if self.child:
            self.pipe.close()
            self.child.kill()
            self.child.join()
        self.child = None

    def scan(self, path: Path, shown: str):
        """A File, or the reason why there is none."""
        if not self.child:
            self.start()
        try:
            self.pipe.send((path, shown))
            if self.pipe.poll(self.timeout):
                return self.pipe.recv()
            reason = f"stopped after {self.timeout:g} s"
        except (EOFError, OSError):
            reason = "the scanner stopped"
        self.stop()
        return reason


def check(paths, max_sizes=7, honour_ignores=True, timeout=10.0):
    files, count, result = [], 0, []
    scanner = Scanner(timeout)
    try:
        for path, shown in collect(paths):
            count += 1
            f = scanner.scan(path, shown)
            if isinstance(f, File):
                files.append(f)
            else:
                rule, level, advice = CHECKS["unread"]
                result.append({"file": shown, "line": 1, "level": level, "check": "unread", "rule": rule,
                               "advice": advice, "excerpt": f})
    finally:
        scanner.stop()
    sizes = defaultdict(list)
    for f in files:
        for px, at in f.sizes:
            if not honour_ignores or not f.allowed("font-sizes", f.line(at)):
                sizes[px].append((f, at))
    if len(sizes) > max_sizes:
        scale = ", ".join(f"{s:g}" for s in sorted(sizes))
        rare = sorted(sizes, key=lambda s: (len(sizes[s]), s))[:len(sizes) - max_sizes]
        for px in rare:
            f, at = sizes[px][0]
            f.add("font-sizes", at, f"{px:g}px, used {len(sizes[px])} times. {len(sizes)} sizes in all: {scale}")
    motion = [(f, at) for f in files for at in f.motion]
    if motion and not any(f.reduced for f in files):
        f, at = motion[0]
        f.add("reduced-motion", at, f"{len(motion)} animated declarations")
    for f in files:
        add_repeats(f, honour_ignores)
        for name, line, excerpt in sorted(set(f.found), key=lambda x: (x[1], x[0])):
            if honour_ignores and f.allowed(name, line):
                continue
            rule, level, advice = CHECKS[name]
            result.append({"file": f.shown, "line": line, "level": level, "check": name, "rule": rule,
                           "advice": advice, "excerpt": excerpt})
    return count, result


def example(rule: str) -> str:
    page = (SKILL / "examples" / "index.html").read_text(encoding="utf-8")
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
        shown = "\n".join(x[cut:] for x in lines).rstrip()
        out += ["", side.capitalize(), re.sub(r"(data:image/\w+;base64,)[^\"]+", r"\1…", shown)]
    return "\n".join(out)


def own_files() -> dict[str, str]:
    """Each file of this copy with the hash Git gives it."""
    out = {}
    for path in sorted(SKILL.rglob("*")):
        if path.is_file() and "__pycache__" not in path.parts and not path.name.startswith("."):
            data = path.read_bytes().replace(b"\r\n", b"\n")
            out[path.relative_to(SKILL).as_posix()] = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
    return out


def not_in_main(mine: dict[str, str]) -> list[str]:
    """Files that differ from main on GitHub. Raises OSError, ValueError or HTTPException if it cannot be known."""
    with urllib.request.urlopen(MAIN, timeout=8) as answer:
        tree = json.load(answer)["tree"]
    theirs = {x["path"]: x["sha"] for x in tree if x["type"] == "blob"}
    return sorted(name for name in mine.keys() | theirs.keys() if mine.get(name) != theirs.get(name))


def browser() -> str | None:
    names = ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome", "msedge", "microsoft-edge", "microsoft-edge-stable")
    paths = [os.environ.get("CHROME_BIN"), *map(shutil.which, names),
             *(f"/Applications/{x}.app/Contents/MacOS/{x}" for x in ("Google Chrome", "Chromium", "Microsoft Edge"))]
    for base in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        if os.environ.get(base):
            paths += [os.path.join(os.environ[base], p) for p in
                      (r"Google\Chrome\Application\chrome.exe", r"Microsoft\Edge\Application\msedge.exe")]
    return next((p for p in paths if p and os.path.isfile(p)), None)


def headless(binary: str, page: Path, *args: str) -> str:
    """Run the browser without a window. The profile is its own and is thrown away."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
        command = [binary, "--headless=new", "--disable-gpu", "--no-first-run",
                   "--virtual-time-budget=5000", f"--user-data-dir={profile}", *args]
        if sys.platform.startswith("linux"):
            command.append("--no-sandbox")
        return subprocess.run([*command, page.as_uri()], capture_output=True, text=True, encoding="utf-8",
                              errors="replace", timeout=60).stdout


# Two columns of pairs, so a picture holds several and is still readable.
SHEET_CSS = """<style>html { overflow: hidden; } .top, main > :not(.pair) { display: none !important; }
main { max-width: none; padding: 24px 32px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 40px 48px; align-items: start; }
.pair { margin: 0; } %s</style>"""


# The movement stopped at one moment: the end of it is the same before and after.
FREEZE = """<script>for (const demo of document.querySelectorAll('.demo'))
  for (const a of demo.shadowRoot.getAnimations({ subtree: true })) { a.pause(); a.currentTime = 450; }</script>"""


def lines(path: Path) -> int:
    return len(path.read_text(encoding="utf-8").splitlines())


KINDS = {"screen": ("app screen", 1280, 1000), "page": ("brand page", 1280, 890), "phone": ("phone", 430, 860), "chart": ("chart", 1280, 1100),
         "diagram": ("diagram", 1280, 900), "motion": ("motion, once it has ended", 1280, 760), "words": ("interface text", 1280, 960),
         "letter": ("email", 760, 940), "slide": ("slide", 1280, 720)}


def draw(binary: str, folder: Path) -> dict[str, list[str]]:
    """Pictures of every example, and the rules each one shows."""
    folder.mkdir(parents=True, exist_ok=True)
    page = (SKILL / "examples" / "index.html").read_text(encoding="utf-8")
    ids = re.findall(r'data-rule="([^"]+)"', page)
    moving = re.findall(r'data-rule="([^"]+)"(?:(?!</section>).)*?class="play"', page, re.S)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as work:
        def variant(name: str, css: str = "", script: str = "") -> Path:
            path = Path(work) / f"{name}.html"
            path.write_text(page.replace("</head>", SHEET_CSS % css + "</head>").replace("</body>", script + "</body>"), encoding="utf-8")
            return path

        measure = """<pre id="heights"></pre><script>document.getElementById('heights').textContent = JSON.stringify(
            [...document.querySelectorAll('.pair')].map((p) => Math.ceil(p.getBoundingClientRect().height)));</script>"""
        dom = headless(binary, variant("measure", script=measure), "--force-prefers-reduced-motion", f"--window-size={SHEET_WIDTH},2000", "--dump-dom")
        found = re.search(r'<pre id="heights"[^>]*>(\[.+?\])</pre>', dom)
        heights = json.loads(html.unescape(found[1])) if found else []
        if len(heights) != len(ids):
            raise RuntimeError("the browser did not draw the examples")
        sheets, tall = [[]], 0
        for i in range(0, len(ids), 2):  # a row of the grid
            row = max(heights[i:i + 2]) + 40
            if sheets[-1] and tall + row > SHEET_HEIGHT:
                sheets.append([])
                tall = 0
            sheets[-1] += ids[i:i + 2]
            tall += row
        jobs = []
        for n, rules in enumerate(sheets, 1):
            shown = ", ".join(f'[data-rule="{x}"]' for x in rules)
            rows = [max(heights[ids.index(x)] for x in rules[i:i + 2]) for i in range(0, len(rules), 2)]
            jobs.append((f"examples-{n}.png", variant(str(n), f".pair:not({shown}) {{ display: none; }}"),
                         SHEET_WIDTH, sum(rows) + 40 * (len(rows) - 1) + 48, rules))
        shown = ", ".join(f'[data-rule="{x}"]' for x in moving)
        jobs.append(("examples-moving.png", variant("moving", f".pair:not({shown}) {{ display: none; }}", FREEZE), SHEET_WIDTH,
                     sum(max(heights[ids.index(x)] for x in moving[i:i + 2]) + 40 for i in range(0, len(moving), 2)) + 8,
                     [*moving, "caught half-way through the movement"]))
        # A whole piece of each kind of work, made without and with this skill, side by side in one picture.
        for kind, (what, wide, high) in KINDS.items():
            scale = min(1, 960 / wide)
            frames = "".join(f'<iframe src="{(SKILL / "examples" / f"{kind}-{side}.html").as_uri()}" scrolling="no" style="border:0;width:{wide}px;height:{high}px;'
                             f'position:absolute;top:0;left:{left}px;transform-origin:0 0;transform:scale({scale})"></iframe>'
                             for side, left in (("without", 0), ("with", round(wide * scale) + 20)))
            both = Path(work) / f"kind-{kind}.html"
            both.write_text(f'<!doctype html><body style="margin:0;background:#888">{frames}', encoding="utf-8")
            jobs.append((f"kind-{kind}.png", both, round(wide * scale) * 2 + 20, round(high * scale), [what]))

        def shoot(job):
            name, source, width, height, _ = job
            target = folder / name
            target.unlink(missing_ok=True)
            still = () if name == "examples-moving.png" else ("--force-prefers-reduced-motion",)
            headless(binary, source, *still, f"--window-size={width},{height}", f"--screenshot={target}")
            if not target.is_file():
                raise RuntimeError(f"the browser did not write {name}")

        with ThreadPoolExecutor(3) as pool:
            list(pool.map(shoot, jobs))
    return {name: rules for name, _, _, _, rules in jobs}


def start(out: str | None) -> int:
    mine, missing = own_files(), []
    version = hashlib.sha1("".join(f"{k}{v}" for k, v in mine.items()).encode()).hexdigest()[:8]
    print(f"Marc's anti-slop, version {version}, in {SKILL}")
    try:
        other = not_in_main(mine)
        print("It is the latest: same files as main on GitHub." if not other else
              "NOT the same as main on GitHub: " + ", ".join(other))
        if other:
            missing.append("this copy is not the latest (normal only on a branch that changes the skill)")
    except (OSError, ValueError, KeyError, http.client.HTTPException) as err:
        print(f"NOT CHECKED against main on GitHub: {err}")
        missing.append("whether this copy is the latest")
    print("\nRead all of these to the last line, whatever the job is. If you got fewer lines, the read stopped halfway: read the rest")
    print(f"  SKILL.md  {lines(SKILL / 'SKILL.md')} lines")
    for name, when in re.findall(r"^\| \[[^\]]+\]\((references/[^)]+)\) \| (.+?) \|$", (SKILL / "SKILL.md").read_text(encoding="utf-8"), re.M):
        print(f"  {name}  {lines(SKILL / name)} lines  {when}")
    page = SKILL / "examples" / "index.html"
    try:
        binary = browser()
        if not binary:
            raise RuntimeError("no Chrome, Chromium or Edge here")
        folder = Path(out).resolve() if out else Path(tempfile.mkdtemp(prefix="anti-slop-"))
        pictures = draw(binary, folder)
        print(f"\nOpen and look at these {len(pictures)} pictures in {folder}")
        print("In examples-*, before on the left and after on the right. In kind-*, the same job done without this skill on the left and with it on the right;")
        print("not every right side won: examples/ledger.md says which and why.")
        for name, rules in pictures.items():
            print(f"  {name}  {', '.join(rules)}")
        print(f"\nWhat a picture cannot show: a row lights up under the pointer (B1), and how things move. In a browser: {page.as_uri()}")
    except (OSError, RuntimeError, ValueError, subprocess.TimeoutExpired) as err:
        print(f"\nNO PICTURES: {err}. Open {page.as_uri()} in a browser and look at it.")
        missing.append("the pictures of the examples")
    if missing:
        print("\nSay this before you start: " + "; ".join(missing) + ".")
    return 1 if missing else 0


def tools() -> int:
    """Which programs of references/tools.md are on this computer. Installs nothing."""
    column = {"win32": 4, "darwin": 5}.get(sys.platform, 6)
    page = (SKILL / "references" / "tools.md").read_text(encoding="utf-8").split("## Programs")[1].split("\n## ")[0]
    missing = []
    for row in re.findall(r"^\| (?!Kind|---)(.+) \|$", page, re.M):
        cells = [x.strip() for x in row.split(" | ")]
        kind, name, _, command = cells[:4]
        found = installed(command.strip("`"))
        print(f"{'here   ' if found else 'missing'}  {kind:21}{name:13}{found or cells[column].strip('`')}")
        if not found:
            missing.append(name)
    print("\nWhat each is for, and what to do without it: references/tools.md. Ask before installing." if missing else "\nAll here.")
    return 0


def installed(command: str) -> str | None:
    if command == "chrome":
        return browser()
    if shutil.which(command):
        return shutil.which(command)
    # Installers that do not add themselves to the PATH.
    places = [Path(os.environ[x]) for x in ("ProgramFiles", "LOCALAPPDATA") if os.environ.get(x)]
    folders = [(p, f"{name}*/{sub}{command}.exe") for p in places for name in (command, f"{command} Foundation/{command}", f"Programs/{command}") for sub in ("", "bin/")]
    folders.append((Path("/Applications"), f"{command}.app/Contents/MacOS/{command}"))
    found = [x for place, pattern in folders if place.is_dir() for x in place.glob(pattern)]
    return str(sorted(found)[-1]) if found else None


def main(argv=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("start", help="which copy this is, what to read, and pictures of the examples")
    s.add_argument("--out", help="folder for the pictures (default: a temporary one)")
    c = sub.add_parser("check", help="scan files or folders")
    c.add_argument("paths", nargs="+")
    c.add_argument("--strict", action="store_true", help="warnings also fail")
    c.add_argument("--json", action="store_true")
    c.add_argument("--only", default="", help="comma-separated checks")
    c.add_argument("--skip", default="", help="comma-separated checks")
    c.add_argument("--brand", action="store_true", help="a brand page: leave its decoration to the eye")
    c.add_argument("--max-sizes", type=int, default=7, help="font sizes allowed in the scanned files (default 7)")
    c.add_argument("--timeout", type=float, default=10.0, help="seconds allowed for one file (default 10)")
    c.add_argument("--all", action="store_true", help="also show what an ignore comment covers")
    e = sub.add_parser("example", help="print one before/after pair")
    e.add_argument("rule")
    sub.add_parser("list", help="list the checks")
    sub.add_parser("tools", help="which design programs are on this computer, and how to get the others")
    a = ap.parse_args(argv)
    if a.cmd == "tools":
        return tools()
    if a.cmd == "start":
        return start(a.out)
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
    if a.brand:
        skip |= BRAND - only
    if (only | skip) - set(CHECKS):
        print("unknown check: " + ", ".join(sorted((only | skip) - set(CHECKS))), file=sys.stderr)
        return 2
    try:
        count, found = check(a.paths, a.max_sizes, not a.all, a.timeout)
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
