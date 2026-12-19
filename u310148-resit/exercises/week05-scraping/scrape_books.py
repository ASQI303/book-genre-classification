import glob
import os

import pandas as pd
from bs4 import BeautifulSoup

all_books = []

# go through all downloaded HTML files
for filepath in glob.glob("data/raw/*.html"):
    label = os.path.basename(filepath).split("-")[0]  # we know that filenames start with genre

    with open(filepath, "r", encoding="utf-8") as f:
        html = f.read()

    soup = BeautifulSoup(html, "html.parser")
    titles = [a["title"] for a in soup.find_all("a") if a.get("title")]

    for t in titles:
        all_books.append({"title": t, "label": label})

# save processed dataset
os.makedirs("data/processed", exist_ok=True)
df = pd.DataFrame(all_books)
df.to_csv("data/processed/week5_books.csv", index=False)

print(f"Saved {len(df)} books into data/processed/week5_books.csv")
