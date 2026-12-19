# 📅 Week 5: Data ingestion & classification

## 🛠️ 1. What I Built

- **Summary**: This week we have learnt how to scrap and fetch data using beautiful soup and also how to clean and store it in SQLite.
- **Key Tools Used**: Beautiful Soup.
- **Artifact Location**:
  - [exercises/week05-scraping/fetch_data.py](https://gitlab.uvt.nl/rmd/2026-fall/u310148/-/blob/resit/exercises/week05-scraping/fetch_data.py) downloads the mystery, poetry and science category pages and saves the raw HTML in `data/raw/`.
  - [exercises/week05-scraping/scrape_books.py](https://gitlab.uvt.nl/rmd/2026-fall/u310148/-/blob/resit/exercises/week05-scraping/scrape_books.py) reads the saved HTML with BeautifulSoup and writes `data/processed/week5_books.csv` (title and genre).
  - [exercises/week05-scraping/clean_books.py](https://gitlab.uvt.nl/rmd/2026-fall/u310148/-/blob/resit/exercises/week05-scraping/clean_books.py) lowercases and trims the titles, saves `data/processed/week5_books_clean.csv` and stores it in SQLite (`data/books.db`).
- **How to Run** (from the repo root, after `make install`; the old `make get_data` target was replaced during the resit):
  ```bash
  python exercises/week05-scraping/fetch_data.py
  python exercises/week05-scraping/scrape_books.py
  python exercises/week05-scraping/clean_books.py
  ```
  On 8 Nov 2026 this saved 53 books and printed a preview of the SQLite table.
- **Resit fix**: the site stopped answering on plain `http`, so the script silently saved empty pages and 0 books. I switched the URLs to `https` and added `raise_for_status()` so a failed download now stops with an error instead of producing an empty dataset.

## 🔍 2. My Exploration

- **What I Investigated Further** *(added during the resit)*: In week 5 itself I didn't go beyond the practical. Looking back, this week's scraper became the base of my final project. In week 7 I extended it into [src/scraper.py](../src/scraper.py) (commit `bca6a42`). Instead of three hard-coded genres read from saved HTML files, it reads the category menu on the live site and collects titles from all 50 categories, which gave me enough labelled data to train a classifier. The trade-off is that the data now depends on a live website (see [data/README.md](../data/README.md)).

## 🤖 3. Use of GenAI

- **What I Asked It To Do**: How to find source, license and retrieval date for scraping website?.
  *During the resit:* I asked a GenAI assistant to make my week 5 scripts run again and to make the scraper from my final project testable.
- **What I Got and Did With It**: I followed the template given and put it in Data provenance document.
  *During the resit:* it found that the site no longer answered on `http`, switched the URLs to `https` and added `raise_for_status()` (commit `9139e61`). It also split [src/scraper.py](../src/scraper.py) into small functions with tests on saved HTML files (`afe9875`), decoded pages as UTF-8 so titles like "Café" stay correct, and added a User-Agent, a 0.2 second pause between requests and sorted output (`65c9cec`). I kept these changes after rerunning the scripts and `make all` and checking the counts (53 books for week 5, 517 scraped and 451 kept for the final pipeline).
- **Risks or Misuses You Noticed**: I notice nothing ambigiouse
  *During the resit:* the old script printed no error but saved 0 books, so code that runs is not proof that it works. A scraper written quickly with GenAI can also send too many requests to a site, which is why the pause and User-Agent were added.

### AI–Reproducibility Connection

- How did your GenAI use (or non-use) affect the reproducibility of your work
  this week?
 We can reproduce this work by using Makefile. Makefile automates commands for scraping, fetching and cleaning. 
- Would the generated code need extra documentation or verification before
  someone else could rely on it? No it is straight forward.
  *During the resit:* the GenAI changes are now checked by the tests in `tests/test_scraper.py` and by `make all`. The live site can still change, so I record the retrieval date and counts in [data/README.md](../data/README.md).

### This Week's Trade-off

- **Efficiency vs. learning**: I did not use much of GenAI this week for learning so it did not save much of time. 
- **If you chose not to use GenAI for something**: I chose GenAI. I did the week 5 scraping from the workbook, and during the resit I used GenAI for the fixes and tests because I had limited time before the deadline.

### Responsible Use

- What did you do to make sure you *understood* the output rather than just
  used it?
  I wrote the code on paprt and understood, how does the BeautifulSoup works. I have also implemented in my last portfolio.
- What principle were you following when you decided that was enough?
  I was trying to do basic scraping. 

## 💬 4. Reflection

- How did this week's work support reproducibility or deployment?
  Web scraping can be useful in reproducibility and deployment by putting URL and timer. So it scrap data at every interval on it's own.
  *Looking back during the resit:* rereading my week 5 code, I realised scraping a live site works against reproducibility, because each run can return different data. The site even changed under me: the old `http` links stopped working and my script quietly produced 0 books. That's why I now record the retrieval date and counts in `data/README.md`, and why the script now fails loudly when a download breaks.
- What was most confusing, or most interesting?
  Most interesting was how simple it is to scrap data from websites. 
- If someone else opened your repo today, what would help them use this part?
  I have add comments on everyline so they can understand what I wrote. 