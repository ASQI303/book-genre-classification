# Earlier weekly exercises

These files are practice work from the weekly practicals. They are not part of the book-category pipeline, but I kept them because my weekly reports link to them.

- `week04-docker/`: my first Dockerfile (week 4). It runs a tiny `train.py` that prints the NumPy version, to check that the container installs a pinned package. Build it with `docker build -t week4 exercises/week04-docker` and run it with `docker run --rm week4`.

Other earlier exercises are still in their original places so existing links keep working:
- `src/textanalyzer.py`, `src/tokenizer.py`, `src/normalize.py`, `src/cleaner.py` and their tests in `tests/` (weeks 2 and 3).
- `deployment/` (week 6 practical: a Streamlit page and an API wrapper; the final API is `src/app.py`).

Moved here during the resit because they are not used by `make all`:
- `week05-scraping/`: the first scraping version (`fetch_data.py`, `scrape_books.py`, `clean_books.py`), see its README.
- `classify.py`: an early training script that reads `data/processed/week5_books_clean.csv`. The pipeline now uses `src/algorithm.py`.
