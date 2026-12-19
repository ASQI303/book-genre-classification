import os
import time

import requests

# genres to fetch
genres = {
    "mystery": "https://books.toscrape.com/catalogue/category/books/mystery_3/index.html",
    "poetry": "https://books.toscrape.com/catalogue/category/books/poetry_23/index.html",
    "science": "https://books.toscrape.com/catalogue/category/books/science_22/index.html"
}

# ensure folder exists
os.makedirs("data/raw", exist_ok=True)

# download & save each genre
for label, url in genres.items():
    filename = f"data/raw/{label}-{time.strftime('%Y%m%d-%H%M%S')}.html"
    resp = requests.get(url, timeout=30)
    resp.raise_for_status()  # stop if the page did not download
    with open(filename, "wb") as f:
        f.write(resp.content)
    print(f"Saved {label} HTML to {filename}")
