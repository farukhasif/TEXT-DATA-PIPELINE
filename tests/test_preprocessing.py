from src.preprocessing import (
    clean_text,
    clean_whitespace,
    is_english,
    normalize_unicode,
    strip_html
)


def test_strip_html():
    assert strip_html("<p>Hello</p>").strip() == "Hello"


def test_normalize_unicode():
    assert normalize_unicode("ｈｅｌｌｏ") == "hello"


def test_clean_whitespace():
    assert clean_whitespace("  Hello   World  ") == "Hello World"


def test_is_english():
    assert is_english("This is a simple English sentence.")


def test_clean_text():
    assert clean_text("<b>Hello</b>   World") == "Hello World"
