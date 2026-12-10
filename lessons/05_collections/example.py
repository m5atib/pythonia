"""05: Lists hold sequences; dictionaries connect keys to values."""

expenses = [
    {"category": "food", "amount": 12.5},
    {"category": "travel", "amount": 5.0},
    {"category": "food", "amount": 7.5},
]
expenses.append({"category": "books", "amount": 15.0})

totals = {}
for expense in expenses:
    category = expense["category"]
    # .get(key, default) handles a category we haven't seen yet.
    totals[category] = totals.get(category, 0) + expense["amount"]

for category, amount in totals.items():
    print(f"{category}: {amount:.2f}")

# Experiments:
# 1. Add another travel expense.
# 2. Print only categories whose total is more than 10.
# 3. Print the grand total using sum(totals.values()).
