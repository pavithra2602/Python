"""
Project 3 - Exploratory Data Analysis (pandas, numpy, seaborn, matplotlib)
Dataset: retail_sales.csv (5,000 orders, 2024-2025)
Run from repo root:  python eda-retail-sales/eda_retail_sales.py
Charts are saved to eda-retail-sales/charts/
Author: Pavithra Menon
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CH = Path(__file__).with_name("charts")
CH.mkdir(exist_ok=True)
sns.set_theme(style="whitegrid", palette="viridis")

df = pd.read_csv(ROOT / "data" / "retail_sales.csv", parse_dates=["order_date"])
df["month"] = df["order_date"].dt.to_period("M").dt.to_timestamp()
df["margin_pct"] = df["profit"] / df["revenue"]

# ---- 1. Structure & quality ----
print(df.shape, "\n", df.dtypes, "\n", df.isna().sum().sum(), "missing values")
print(df.describe().T[["mean", "std", "min", "50%", "max"]].round(2))

# ---- 2. Key business questions ----
print("\nTop category by revenue:\n", df.groupby("category")["revenue"].sum().sort_values(ascending=False).round(0))
print("\nLoss-making orders: {:.1%}".format((df["profit"] < 0).mean()))
print("\nAvg margin by discount level:\n", df.groupby("discount")["margin_pct"].mean().round(3))

# ---- 3. Charts ----
fig, ax = plt.subplots(figsize=(11, 4))
df.groupby("month")["revenue"].sum().plot(ax=ax, marker="o", color="#4c3fb5")
ax.set(title="Monthly Revenue Trend (festive Q4 spike visible)", ylabel="Revenue", xlabel="")
plt.tight_layout(); plt.savefig(CH / "01_monthly_revenue.png", dpi=130); plt.close()

fig, ax = plt.subplots(figsize=(8, 4.5))
order = df.groupby("category")["revenue"].sum().sort_values().index
sns.barplot(data=df, y="category", x="revenue", estimator="sum", order=order, errorbar=None, ax=ax)
ax.set(title="Revenue by Category", xlabel="Total revenue", ylabel="")
plt.tight_layout(); plt.savefig(CH / "02_revenue_by_category.png", dpi=130); plt.close()

fig, ax = plt.subplots(figsize=(8, 4.5))
sns.boxplot(data=df, x="category", y="unit_price", ax=ax)
ax.set(title="Price Distribution by Category", xlabel="")
plt.xticks(rotation=20); plt.tight_layout(); plt.savefig(CH / "03_price_boxplot.png", dpi=130); plt.close()

fig, ax = plt.subplots(figsize=(7, 5.5))
sns.heatmap(df[["unit_price", "quantity", "discount", "revenue", "cost", "profit"]].corr(),
            annot=True, fmt=".2f", cmap="coolwarm", ax=ax)
ax.set_title("Correlation Heatmap")
plt.tight_layout(); plt.savefig(CH / "04_correlation.png", dpi=130); plt.close()

pivot = df.pivot_table(index="region", columns="category", values="profit", aggfunc="sum")
fig, ax = plt.subplots(figsize=(9, 4))
sns.heatmap(pivot, annot=True, fmt=".0f", cmap="YlGnBu", ax=ax)
ax.set_title("Profit: Region x Category")
plt.tight_layout(); plt.savefig(CH / "05_region_category_profit.png", dpi=130); plt.close()

fig, ax = plt.subplots(figsize=(7, 4))
sns.barplot(data=df, x="discount", y="margin_pct", errorbar=None, ax=ax)
ax.set(title="Higher discounts squeeze margins", ylabel="Avg profit margin")
plt.tight_layout(); plt.savefig(CH / "06_discount_vs_margin.png", dpi=130); plt.close()

print("\nCharts saved to", CH)
