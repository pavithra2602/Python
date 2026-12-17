# Data Cleaning (Pandas & NumPy)

_Author: Pavithra Menon_
**Input:** `data/dirty_customers.csv` (1,580 rows of messy data) -> **Output:** `data/clean_customers.csv`

| Problem | Technique |
|---|---|
| Duplicate rows | `drop_duplicates()` |
| Inconsistent text (`kochi`, `COCHIN`, `Kochi `) | `str.strip().str.title()` + `replace` |
| Gender coded 8 ways | normalised with a mapping dict |
| 5 different date formats | custom parser trying each format |
| Impossible ages (-5, 150, 999) | range validation -> NaN |
| Salary outliers (9,999,999) | IQR rule + winsorising |
| Missing values | flag columns + median imputation |
| Email typos (`gmial.com`) | string replace + regex validation |

**Run:** `python data-cleaning/data_cleaning.py`
