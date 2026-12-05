import re
import html
import unicodedata

from langdetect import detect, DetectorFactory

DetectorFactory.seed = 0


def strip_html(text):
    text = re.sub(r"<[^>]+>", " ", text)
    return html.unescape(text)


def normalize_unicode(text):
    return unicodedata.normalize("NFKC", text)


def clean_whitespace(text):
    return re.sub(r"\s+", " ", text).strip()


def is_english(text):
    try:
        return detect(text[:1000]) == "en"
    except Exception:
        return False


def clean_text(text):
    return clean_whitespace(
        normalize_unicode(strip_html(text))
    )
