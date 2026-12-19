from src.normalize import normalize


def test_normalize_basic():
    assert normalize("hello world") == "hello world"


def test_normalize_collapses_extra_spaces():
    assert normalize("  Hello   WORLD ") == "hello world"


def test_normalize_keeps_case_when_asked():
    assert normalize("Hello WORLD", lowercase=False) == "Hello WORLD"
