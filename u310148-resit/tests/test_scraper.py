"""
Tests for the scraper's parsing, using saved HTML in tests/fixtures/ so they run without internet.
"""
from pathlib import Path

import src.scraper
from src.scraper import get_html, parse_books, parse_categories

FIXTURES = Path(__file__).parent / "fixtures"


def test_parse_categories_skips_the_top_level_books_link():
    html = (FIXTURES / "home.html").read_text(encoding="utf-8")
    categories = parse_categories(html, "https://books.toscrape.com/")
    assert [name for name, _ in categories] == ["Poetry", "Travel"]
    assert categories[0][1] == "https://books.toscrape.com/catalogue/category/books/poetry_23/index.html"


def test_parse_books_uses_full_title_attribute():
    html = (FIXTURES / "category_poetry.html").read_text(encoding="utf-8")
    books = parse_books(html, "Poetry")
    # The link text is cut off ("The Poems of ..."), the title attribute is complete.
    assert books == [
        {"title": "Collected Poems", "label": "Poetry"},
        {"title": "The Poems of Emily", "label": "Poetry"},
    ]


def test_get_html_decodes_utf8_title(monkeypatch):
    class FakeResponse:
        # The site sends no charset, so .text would garble this.
        content = "Café Noah’s Ark".encode("utf-8")

        def raise_for_status(self):
            pass

    monkeypatch.setattr(
        "src.scraper.requests.get", lambda url, headers=None, timeout=None: FakeResponse()
    )
    assert get_html("https://example.com") == "Café Noah’s Ark"


def test_scrape_collects_every_category_sorted(monkeypatch):
    base = "https://books.toscrape.com/"
    pages = {
        base: (FIXTURES / "home.html").read_text(encoding="utf-8"),
    }
    poetry_url = [url for name, url in parse_categories(pages[base], base) if name == "Poetry"][0]
    pages[poetry_url] = (FIXTURES / "category_poetry.html").read_text(encoding="utf-8")
    travel_url = [url for name, url in parse_categories(pages[base], base) if name == "Travel"][0]
    pages[travel_url] = (FIXTURES / "category_travel.html").read_text(encoding="utf-8")
    monkeypatch.setattr(src.scraper, "get_html", lambda url: pages[url])

    df = src.scraper.scrape(base, delay=0)

    assert list(df.columns) == ["title", "label"]
    assert list(zip(df["label"], df["title"])) == [
        ("Poetry", "Collected Poems"),
        ("Poetry", "The Poems of Emily"),
        ("Travel", "A Walk Across Spain"),
        ("Travel", "Café Journeys"),
    ]
