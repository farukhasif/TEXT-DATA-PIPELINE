from src.preprocessing import (
    strip_html,
    normalize_unicode,
    clean_whitespace,
    is_english,
    clean_text,
)


def test_strip_html():
    assert strip_html("<p>Hello &amp; welcome</p>").strip() == "Hello & welcome"


def test_normalize_unicode():
    assert normalize_unicode("ｈｅｌｌｏ") == "hello"


def test_clean_whitespace():
    assert clean_whitespace("  a   b \n\n c  ") == "a b c"


def test_is_english():
    assert is_english("This is a simple English sentence for testing.")
    assert not is_english("Ceci est une phrase écrite en français pour le test.")


def test_clean_text():
    assert clean_text("<b>Hi</b>   there") == "Hi there"
