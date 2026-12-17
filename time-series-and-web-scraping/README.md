# Time Series Forecasting + Web Scraping

_Author: Pavithra Menon_

## 10a. Time Series Forecasting (`time_series_forecast.py`)
Monthly demand 2018-2024 (trend + yearly seasonality). Compared on a 12-month hold-out:
seasonal-naive baseline vs trend+seasonality regression vs gradient boosting with lag features.
Outputs `forecast.png` and `forecast_next_12_months.csv`.

**Key idea for interviews:** always beat the naive baseline, and validate with a time-based split (never random split).

## 10b. Web Scraping (`web_scraper.py`)
Scrapes 1,000 books from books.toscrape.com -> `books.csv` (title, price, rating, stock).
Parser logic has an offline self-test: `python web_scraper.py --test`.

## Make it truly "yours"
Replace these with a topic you care about (cricket stats, Kerala tourism, stock prices, Spotify data) - original
projects stand out far more than the standard ones.
