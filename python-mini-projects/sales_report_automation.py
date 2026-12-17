"""
Project 1b - Sales Report Automation
Reads raw sales CSV, computes KPIs with plain Python (loops, dicts, functions),
and writes a text report. Shows core-Python skills before moving on to pandas.
Run from repo root:  python python-mini-projects/sales_report_automation.py
Author: Pavithra Menon
"""
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
rows = list(csv.DictReader(open(ROOT / "data" / "retail_sales.csv")))

rev_by_region = defaultdict(float)
rev_by_cat = defaultdict(float)
profit = 0.0
for r in rows:
    rev_by_region[r["region"]] += float(r["revenue"])
    rev_by_cat[r["category"]] += float(r["revenue"])
    profit += float(r["profit"])

total = sum(rev_by_region.values())
lines = [
    "SALES REPORT",
    "=" * 40,
    f"Orders        : {len(rows):,}",
    f"Total revenue : {total:,.0f}",
    f"Total profit  : {profit:,.0f}  ({profit / total:.1%} margin)",
    "",
    "Revenue by region:",
    *[f"  {k:<8}{v:>14,.0f}  ({v / total:.1%})" for k, v in sorted(rev_by_region.items(), key=lambda x: -x[1])],
    "",
    "Revenue by category:",
    *[f"  {k:<16}{v:>12,.0f}" for k, v in sorted(rev_by_cat.items(), key=lambda x: -x[1])],
]
report = "\n".join(lines)
print(report)
(Path(__file__).with_name("sales_report.txt")).write_text(report)
