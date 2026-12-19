from src.textanalyzer import textanalyzer

ta = textanalyzer("Hello World")

def test_upper_count():
    assert ta.count_uppercase(ta.text) == 2

def test_lower_count():
    assert ta.count_lowercase(ta.text) == 8

def test_spaces_count():
    assert ta.count_spaces(ta.text) == 1
