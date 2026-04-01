"""
utils.py
--------
Shared helper functions for formatting, input validation,
and display used across the application.
"""

import os
from datetime import date, datetime
from typing import Optional

APP_NAME = "Rainy Day Cash"
VERSION = "1.0.0"


def clear_screen() -> None:
    """Clear the terminal. Works on Windows (cls) and Unix (clear)."""
    os.system("cls" if os.name == "nt" else "clear")


def print_banner() -> None:
    """Display the application header."""
    print()
    print("  ☂  ─────────────────────────────────── ☂")
    print(f"       {APP_NAME}  v{VERSION}")
    print("       Your personal cash tracker")
    print("  ☂  ─────────────────────────────────── ☂")
    print()


def format_currency(amount: float) -> str:
    """Format a float as a dollar string (e.g., $1,234.56)."""
    sign = "-" if amount < 0 else ""
    return f"{sign}${abs(amount):,.2f}"


# ── Input Validators ────────────────────────────────────────────


def get_valid_amount(prompt: str) -> float:
    """Repeatedly prompt until the user enters a positive number."""
    while True:
        raw = input(prompt).strip().replace("$", "").replace(",", "")
        try:
            value = float(raw)
            if value <= 0:
                print("  Amount must be greater than zero.")
                continue
            return round(value, 2)
        except ValueError:
            print("  Please enter a valid number.")


def get_valid_date(prompt: str, allow_empty: bool = True) -> Optional[str]:
    """Prompt for a YYYY-MM-DD date. Returns today if left blank.

    Args:
        prompt:      The input prompt string.
        allow_empty: When True, an empty input returns None (keep current).
                     When False, an empty input defaults to today's date.
    """
    while True:
        raw = input(prompt).strip()
        if not raw:
            return None if allow_empty else str(date.today())
        try:
            datetime.strptime(raw, "%Y-%m-%d")
            return raw
        except ValueError:
            print("  Invalid format. Use YYYY-MM-DD.")


def confirm_action(prompt: str) -> bool:
    """Return True if the user types 'y' or 'yes'."""
    response = input(prompt).strip().lower()
    return response in ("y", "yes")
