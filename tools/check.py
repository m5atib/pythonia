"""Check your practice solutions: python tools/check.py 01 (or all).

You don't need to understand this file yet. Later, read it to learn about
imports, automated checks, temporary directories, and command-line arguments.
"""

import argparse
from copy import deepcopy
import importlib.util
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
LESSONS = {
    "01": "01_basics",
    "02": "02_conditions",
    "03": "03_loops",
    "04": "04_functions",
    "05": "05_collections",
    "06": "06_files",
}


def expect(actual, expected) -> None:
    if actual != expected:
        raise AssertionError(f"Expected {expected!r}; got {actual!r}")


def check_basics(module) -> None:
    expect(module.greet("  sam  "), "Hello, Sam!")
    expect(module.greet("aLEX smith"), "Hello, Alex Smith!")
    expect(module.greet("   "), "Hello, friend!")
    expect(module.greet(""), "Hello, friend!")


def check_conditions(module) -> None:
    for total, member, fee in [
        (0, False, 7), (50, True, 3), (99.99, False, 7),
        (99.99, True, 3), (100, False, 0), (100, True, 0),
        (150, False, 0), (150, True, 0),
    ]:
        expect(module.delivery_fee(total, member), fee)


def check_loops(module) -> None:
    for limit, total in [(0, 0), (1, 0), (2, 2), (5, 6), (6, 12), (10, 30)]:
        expect(module.sum_even(limit), total)


def check_functions(module) -> None:
    expect(module.discounted_price(30), 30.0)
    for price, discount, expected in [
        (80, 25, 60.0), (19.99, 10, 17.99), (50, 100, 0.0),
        (0, 20, 0.0), (12.34, 0, 12.34), (100, 15, 85.0),
    ]:
        expect(module.discounted_price(price, discount), expected)


def check_collections(module) -> None:
    expenses = [
        {"category": "food", "amount": 10},
        {"category": "travel", "amount": 5},
        {"category": "food", "amount": 2.5},
        {"category": "books", "amount": 0},
    ]
    original = deepcopy(expenses)
    expect(module.category_totals(expenses), {"food": 12.5, "travel": 5, "books": 0})
    expect(expenses, original)
    expect(module.category_totals([]), {})


def check_files(module) -> None:
    # Your checks never touch the practice data or your project data.
    with TemporaryDirectory() as directory:
        path = Path(directory) / "shopping.json"
        expect(module.load_items(path), [])
        expect(path.exists(), False)
        items = ["milk", "bread", "تفاح"]
        expect(module.save_items(path, items), None)
        expect(json.loads(path.read_text(encoding="utf-8")), items)
        expect(module.load_items(path), items)
        module.save_items(path, [])
        expect(module.load_items(path), [])
        path.write_text("invalid JSON", encoding="utf-8")
        try:
            module.load_items(path)
        except json.JSONDecodeError:
            pass
        else:
            raise AssertionError("Invalid JSON should raise json.JSONDecodeError.")


CHECKS = {
    "01": check_basics,
    "02": check_conditions,
    "03": check_loops,
    "04": check_functions,
    "05": check_collections,
    "06": check_files,
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lesson", choices=[*LESSONS, "all"], help="Lesson number or all")
    args = parser.parse_args()
    selected = list(LESSONS) if args.lesson == "all" else [args.lesson]
    passed = 0

    for number in selected:
        path = ROOT / "lessons" / LESSONS[number] / "exercise.py"
        try:
            spec = importlib.util.spec_from_file_location(f"exercise_{number}", path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            CHECKS[number](module)
        except NotImplementedError as error:
            print(f"TODO {number}: {error}")
        except Exception as error:
            print(f"FAIL {number}: {type(error).__name__}: {error}")
            print(f"     Review {path.relative_to(ROOT)} and try again.")
        else:
            print(f"PASS {number}: all checks passed.")
            passed += 1

    print(f"\n{passed}/{len(selected)} lesson(s) complete.")
    if passed != len(selected):
        print("Replace the placeholders in exercise.py, then run this command again.")
        return 1
    print("Try another experiment, or move on to the next lesson or project!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
