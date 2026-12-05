import re
import unicodedata


def normalize_identifier(text):
    """Lower-case ASCII words joined by single hyphens.

    Accents are folded (``Café`` -> ``cafe``), ``&`` becomes ``and`` and every
    other non-alphanumeric run becomes one hyphen.
    """
    text = unicodedata.normalize("NFKD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = text.replace("&", " and ").lower()
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")
