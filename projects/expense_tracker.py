"""A working command-line expense tracker to extend after lesson 6.

Your challenges:
1. Show totals by category (reuse your lesson 5 solution).
2. Add a date to each new expense using datetime.date.today().isoformat().
3. Add a command to delete an expense by its list number.
4. Add a monthly budget and show how much remains.

Amounts are stored as integer cents to avoid floating-point money errors.
The Decimal import is an extra learning opportunity; focus on the menu first.
"""

import json
from decimal import Decimal, InvalidOperation
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "data" / "expenses.json"


def load_expenses(path: Path) -> list[dict]:
    try:
        expenses = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return []

    if not isinstance(expenses, list):
        raise ValueError("The saved expenses must be a JSON list.")
    for expense in expenses:
        if (
            not isinstance(expense, dict)
            or not isinstance(expense.get("category"), str)
            or not expense["category"].strip()
            or type(expense.get("cents")) is not int
            or expense["cents"] <= 0
        ):
            raise ValueError("A saved expense needs a category and positive integer cents.")
    return expenses


def save_expenses(path: Path, expenses: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    # Replace the old file only after writing the new contents successfully.
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(expenses, indent=2), encoding="utf-8")
    temporary.replace(path)


def parse_cents(text: str) -> int:
    try:
        amount = Decimal(text)
    except InvalidOperation:
        raise ValueError("Enter a positive amount with at most two decimal places.") from None

    if not amount.is_finite() or amount <= 0:
        raise ValueError("Enter a positive amount.")
    cents = amount * 100
    if cents != cents.to_integral_value():
        raise ValueError("Use at most two decimal places, for example 12.50.")
    return int(cents)


def format_money(cents: int) -> str:
    return f"{cents // 100}.{cents % 100:02d}"


def main() -> None:
    try:
        expenses = load_expenses(DATA_FILE)
    except (ValueError, OSError) as error:
        print(f"Couldn't read {DATA_FILE}: {error}")
        print("Check the saved file before running again.")
        return

    print("Expense tracker — use one currency for all entries.")
    while True:
        command = input("\n[a]dd  [l]ist  [q]uit: ").strip().lower()
        if command == "q":
            return
        if command == "a":
            category = input("Category: ").strip().lower()
            if not category:
                print("Please enter a category.")
                continue
            try:
                cents = parse_cents(input("Amount (e.g. 12.50): ").strip())
            except ValueError as error:
                print(error)
                continue

            updated = expenses + [{"category": category, "cents": cents}]
            try:
                save_expenses(DATA_FILE, updated)
            except OSError as error:
                print(f"Couldn't save the expense: {error}")
                continue
            expenses = updated
            print("Saved.")
        elif command == "l":
            if not expenses:
                print("No expenses yet. Add your first one!")
            for number, expense in enumerate(expenses, start=1):
                print(f"{number}. {expense['category']}: {format_money(expense['cents'])}")
            total = sum(expense["cents"] for expense in expenses)
            print(f"Total: {format_money(total)}")
        else:
            print("Choose a, l, or q.")


if __name__ == "__main__":
    main()
