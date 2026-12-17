"""
Project 1c - Password Strength Checker (functions + regex)
Run:  python password_strength_checker.py
Author: Pavithra Menon
"""
import re


def score_password(pw: str) -> tuple[int, list[str]]:
    checks = {
        "at least 8 characters": len(pw) >= 8,
        "an uppercase letter": bool(re.search(r"[A-Z]", pw)),
        "a lowercase letter": bool(re.search(r"[a-z]", pw)),
        "a digit": bool(re.search(r"\d", pw)),
        "a special character": bool(re.search(r"[^\w\s]", pw)),
        "no 3+ repeated characters": not re.search(r"(.)\1\1", pw),
    }
    missing = [f"Add {k}" for k, ok in checks.items() if not ok]
    return sum(checks.values()), missing


if __name__ == "__main__":
    for pw in ["password", "Hello123", "Tr0ub4dor&3!", "aaa111"]:
        s, tips = score_password(pw)
        label = "Strong" if s >= 6 else "Medium" if s >= 4 else "Weak"
        print(f"{pw!r:<18} {s}/6  {label:<7} {tips}")
