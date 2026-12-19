
"""
This will scrap book title and to the catogery where it belong.
I used similar approach as we did in the practical.
Run with: python -m src.scraper
The parsing is split into small functions so it can be tested on saved HTML
(tests/fixtures/) without internet.
"""

import time
from pathlib import Path
from urllib.parse import urljoin

import pandas as pd
import requests
from bs4 import BeautifulSoup

URL = "https://books.toscrape.com/"  # The target website
OUTPUT_PATH = Path("data/processed/books.csv")
HEADERS = {"User-Agent": "book-category-predictor (student portfolio, polite scraper)"}
DELAY_SECONDS = 0.2  # pause between page requests so the website is not hammered


def get_html(url):
    """Download a page and fail loudly if the site returns an error."""
    response = requests.get(url, headers=HEADERS, timeout=30)  # Download the page url
    response.raise_for_status()
    # The site sends no charset, so response.text would guess Latin-1 and garble titles.
    return response.content.decode("utf-8")


def parse_categories(html, base_url=URL):
    """Return a list of (category, full_url) from the left-side menu of the home page."""
    soup = BeautifulSoup(html, "html.parser")  # passes raw HTML into readable structure.
    category_links = soup.select("div.side_categories ul li ul li a")
    return [(link.get_text(strip=True), urljoin(base_url, link["href"])) for link in category_links]


def parse_books(html, category):
    """Return a list of {"title", "label"} dicts for every book on one category page."""
    cat_soup = BeautifulSoup(html, "html.parser")  # converts category page to a searchable form
    books = cat_soup.find_all("article", class_="product_pod")  # Find the book containers
    return [{"title": book.select_one("h3 a")["title"], "label": category} for book in books]


def scrape(url=URL, delay=DELAY_SECONDS):
    """Scrape the first page of every category into a DataFrame (title, label), sorted by both."""
    all_books = []  # Empty list to collect titles.
    for category, page_url in parse_categories(get_html(url), url):  # Loop through every category
        time.sleep(delay)
        all_books.extend(parse_books(get_html(page_url), category))
    df = pd.DataFrame(all_books, columns=["title", "label"])
    return df.sort_values(["label", "title"]).reset_index(drop=True)


def main():
    df = scrape()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)  # Create processed folder (git-ignored)
    df.to_csv(OUTPUT_PATH, index=False)
    print(f"Saved {len(df)} books into {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
