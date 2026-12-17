"""
Project 2 - Data Cleaning with Pandas & NumPy
Cleans a deliberately messy customer dataset: duplicates, missing values,
inconsistent text, mixed date formats, impossible values and outliers.
Run from repo root:  python data-cleaning/data_cleaning.py
Author: Pavithra Menon
"""
import numpy as np
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "dirty_customers.csv")
log = {"rows_raw": len(df)}

print("=== BEFORE ===")
print(df.isna().sum()[lambda s: s > 0])
print("Duplicate rows:", df.duplicated().sum())

# 1. Remove exact duplicates
df = df.drop_duplicates().copy()
log["duplicates_removed"] = log["rows_raw"] - len(df)

# 2. Standardise text
df["Name"] = df["Name"].str.strip().str.title()
df["City"] = (df["City"].str.strip().str.title()
              .replace({"Cochin": "Kochi", "New Delhi": "Delhi"}))
df["Gender"] = df["Gender"].str.strip().str.lower().map(
    {"m": "Male", "male": "Male", "f": "Female", "female": "Female"})

# 3. Parse mixed date formats (each format handled explicitly)
def parse_date(s):
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%B %d, %Y", "%Y/%m/%d", "%d-%m-%Y"):
        try:
            return pd.to_datetime(s, format=fmt)
        except (ValueError, TypeError):
            continue
    return pd.NaT

df["JoinDate"] = df["JoinDate"].apply(parse_date)

# 4. Impossible values -> NaN (age must be 18-100)
bad_age = ~df["Age"].between(18, 100) & df["Age"].notna()
log["impossible_ages_set_to_nan"] = int(bad_age.sum())
df.loc[bad_age, "Age"] = np.nan

# 5. Outliers in Salary using IQR rule -> cap (winsorise)
q1, q3 = df["Salary"].quantile([.25, .75])
iqr = q3 - q1
lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
out = (df["Salary"] < lo) | (df["Salary"] > hi)
log["salary_outliers_capped"] = int(out.sum())
df["Salary"] = df["Salary"].clip(lo, hi)

# 6. Missing values: median imputation (robust to outliers), flag them first
df["Age_was_missing"] = df["Age"].isna()
df["Salary_was_missing"] = df["Salary"].isna()
df["Age"] = df["Age"].fillna(df["Age"].median()).astype(int)
df["Salary"] = df["Salary"].fillna(df["Salary"].median()).round(0)

# 7. Validate / fix emails (common typo gmial.com)
df["Email"] = df["Email"].str.replace("gmial.com", "gmail.com", regex=False)
df["Email"] = df["Email"].fillna("unknown@missing.com")
df["Email_valid"] = df["Email"].str.match(r"^[\w.]+@[\w]+\.\w+$")

log["rows_clean"] = len(df)
print("\n=== AFTER ===")
print(df.isna().sum().sum(), "missing values left")
print(df.describe(include="all").T[["count", "unique", "mean", "min", "max"]].head(10))
print("\nCleaning log:", log)

out_path = ROOT / "data" / "clean_customers.csv"
df.to_csv(out_path, index=False)
print("Saved", out_path)
