"""Return a dictionary containing the total amount for each category.

category_totals([
    {"category": "food", "amount": 10},
    {"category": "travel", "amount": 5},
    {"category": "food", "amount": 2},
]) -> {"food": 12, "travel": 5}

An empty list should return {}. Don't change the input list or its dictionaries.
Assume each expense has a string category and a numeric amount.
"""


def category_totals(expenses: list[dict]) -> dict[str, float]:
    raise NotImplementedError("Group expenses using a dictionary and a loop.")


if __name__ == "__main__":
    print(category_totals([{"category": "food", "amount": 10}]))
