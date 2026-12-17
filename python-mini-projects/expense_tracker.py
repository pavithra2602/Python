"""
Project 1a - Personal Expense Tracker (pure Python, no libraries)
Solves a real problem: record expenses, see totals per category and flag overspending.
Run:  python expense_tracker.py
Author: Pavithra Menon
"""
import json
from collections import defaultdict
from datetime import date
from pathlib import Path

FILE = Path(__file__).with_name("expenses.json")
BUDGET = {"Food": 6000, "Transport": 2500, "Rent": 12000, "Entertainment": 2000, "Other": 3000}


def load():
    return json.loads(FILE.read_text()) if FILE.exists() else []


def save(expenses):
    FILE.write_text(json.dumps(expenses, indent=2))


def add_expense(expenses, category, amount, note=""):
    if category not in BUDGET:
        raise ValueError(f"Category must be one of {list(BUDGET)}")
    if amount <= 0:
        raise ValueError("Amount must be positive")
    expenses.append({"date": date.today().isoformat(), "category": category,
                     "amount": amount, "note": note})


def summary(expenses):
    totals = defaultdict(float)
    for e in expenses:
        totals[e["category"]] += e["amount"]
    print(f"\n{'Category':<15}{'Spent':>10}{'Budget':>10}  Status")
    print("-" * 45)
    for cat, limit in BUDGET.items():
        spent = totals.get(cat, 0)
        status = "OVER BUDGET" if spent > limit else "ok"
        print(f"{cat:<15}{spent:>10.0f}{limit:>10}  {status}")
    print("-" * 45)
    print(f"{'TOTAL':<15}{sum(totals.values()):>10.0f}{sum(BUDGET.values()):>10}")


def main():
    expenses = load()
    while True:
        print("\n1) Add expense  2) Summary  3) Quit")
        choice = input("Choose: ").strip()
        if choice == "1":
            try:
                cat = input(f"Category {list(BUDGET)}: ").strip().title()
                amt = float(input("Amount: "))
                add_expense(expenses, cat, amt, input("Note (optional): "))
                save(expenses)
                print("Saved.")
            except ValueError as err:
                print("Error:", err)
        elif choice == "2":
            summary(expenses)
        elif choice == "3":
            break


if __name__ == "__main__":
    main()
