# Python for Data Analytics

Python projects for data analytics: core Python, data cleaning with Pandas & NumPy, and exploratory data analysis.

| Project | What it shows | Tools |
|---|---|---|
| [python-mini-projects](python-mini-projects) | Expense tracker, sales-report automation, password checker | Core Python, regex, file I/O |
| [data-cleaning](data-cleaning) | Cleaning a messy 1,580-row customer dataset (duplicates, missing values, outliers, mixed dates) | Pandas, NumPy |
| [eda-retail-sales](eda-retail-sales) | Exploratory analysis of 5,000 retail orders with 6 charts | Pandas, Seaborn, Matplotlib |
| [time-series-and-web-scraping](time-series-and-web-scraping) | 12-month demand forecast vs a naive baseline (~2% MAPE), plus a BeautifulSoup scraper | scikit-learn, BeautifulSoup |

## Run
```bash
pip install -r requirements.txt
python data-cleaning/data_cleaning.py
python time-series-and-web-scraping/time_series_forecast.py
```
> Datasets in `data/` are synthetic (generated for learning), so findings describe a simulated business.

**Author:** Pavithra Menon · pavithramenon2002@gmail.com
