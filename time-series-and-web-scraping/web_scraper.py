"""
Project 10b - Web Scraping (requests + BeautifulSoup)
Scrapes book titles, prices, ratings and availability from books.toscrape.com
(a site built for scraping practice) across all 50 pages and saves books.csv.

Run (needs internet):  python time-series-and-web-scraping/web_scraper.py
Offline self-test of the parser:  python web_scraper.py --test

Scraping etiquette: check robots.txt, add delays, identify your client, never scrape personal data.
Author: Pavithra Menon
"""
import sys, time
from pathlib import Path
import pandas as pd

BASE = "https://books.toscrape.com/catalogue/page-{}.html"
RATING = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def parse_page(html: str) -> list[dict]:
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(html, "html.parser")
    books = []
    for art in soup.select("article.product_pod"):
        books.append({
            "title": art.h3.a["title"],
            "price_gbp": float(art.select_one("p.price_color").text.replace("Â", "").replace("£", "")),
            "rating": RATING[art.select_one("p.star-rating")["class"][1]],
            "in_stock": "In stock" in art.select_one("p.availability").text,
        })
    return books


def scrape(pages=50, delay=0.5) -> pd.DataFrame:
    import requests
    rows = []
    with requests.Session() as s:
        s.headers["User-Agent"] = "portfolio-learning-project (student)"
        for p in range(1, pages + 1):
            r = s.get(BASE.format(p), timeout=15)
            if r.status_code != 200:
                break
            rows += parse_page(r.text)
            time.sleep(delay)
    return pd.DataFrame(rows)


SAMPLE = """<article class="product_pod"><p class="star-rating Three"></p><h3><a title="A Light in the Attic">A Light...</a></h3>
<div><p class="price_color">£51.77</p><p class="availability"> In stock </p></div></article>
<article class="product_pod"><p class="star-rating Five"></p><h3><a title="Tipping the Velvet">Tipping...</a></h3>
<div><p class="price_color">£53.74</p><p class="availability"> Out of stock </p></div></article>"""

if __name__ == "__main__":
    if "--test" in sys.argv:
        out = parse_page(SAMPLE)
        assert out[0] == {"title": "A Light in the Attic", "price_gbp": 51.77, "rating": 3, "in_stock": True}
        assert out[1]["in_stock"] is False and out[1]["rating"] == 5
        print("Parser self-test passed:", out)
    else:
        df = scrape()
        df.to_csv(Path(__file__).with_name("books.csv"), index=False)
        print(df.shape); print(df.groupby("rating")["price_gbp"].agg(["count", "mean"]).round(2))
