# tests/test_cleaner.py
import pytest

from src.cleaner import TextNormalizer


def test_class_uses_stored_flag():
    cleaner = TextNormalizer(lowercase=True)
    assert cleaner.normalize("hello world") == "hello world"
    assert cleaner.token_count("Hello   WORLD") == 2


def test_empty_text():
    cleaner = TextNormalizer()
    with pytest.raises(ValueError):
        cleaner.tokenize("")
    with pytest.raises(ValueError):
        cleaner.tokenize("   ")
