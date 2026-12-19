# Data

The data is not committed to git. `make scrape` creates it, and `data/*` is git-ignored except for this README.

## Source
[Books to Scrape](https://books.toscrape.com/), a sandbox bookshop built for web-scraping practice.
`src/scraper.py` reads the category menu on the home page and, for every category, collects the title of each book on that category's first page.

## What is produced
`make scrape` writes `data/processed/books.csv`, with two columns:
- `title`: the book title (from the `title` attribute of the book link, read as UTF-8), sorted by `label` and `title`
- `label`: the category name, used as the prediction target

`make clean-data` (`src/clean_file.py`) reads that file and writes a new file, `data/processed/books_clean.csv`, so the scraped file is not overwritten. It removes missing and empty titles, duplicate titles, the placeholder categories "Default" and "Add a comment", and categories with fewer than 5 books. The model and the checks use `books_clean.csv`.

**Numbers from my fresh-clone run on 18 Nov 2026:** 517 books scraped in 50 categories; `books_clean.csv` has 451 rows in 33 categories. SHA-256 of `books_clean.csv`: `7a5b0effc0cbf0a565384b7287c3d0ca3091fe8ac5741e38a319c82d5b19e5a2`. The results of that run are in [docs/evidence/](../docs/evidence/). An earlier run on 8 November 2026 also gave 517 and 451.

The week 5 exercise scripts in `exercises/week05-scraping/` write `week5_books.csv` and `week5_books_clean.csv` instead, so they never overwrite these files.

## License
The site states no explicit data license. It is a public sandbox intended for scraping practice, and the data is fictional shop content.

## Reproducibility notes
- The site is live, so a future run could return different books if the site changes. The row counts above let you check whether you got the same data.
- Only the first page of each category is scraped, so large categories are under-represented.

## How to reproduce
```bash
make scrape clean-data
```
