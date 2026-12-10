"""04: Functions give a name to reusable work. Return values can be reused."""


def price_with_tax(price: float, tax_percent: float = 15) -> float:
    tax = price * tax_percent / 100
    return round(price + tax, 2)


# float and -> float are type hints: documentation for you and your editor.
# They don't convert values or enforce types at runtime.
first_price = price_with_tax(20)
second_price = price_with_tax(50, tax_percent=10)
print(f"First price: {first_price}")
print(f"Second price: {second_price}")
print(f"Combined: {first_price + second_price}")

# Experiments:
# 1. Call the function with three different prices.
# 2. Change its default tax percentage.
# 3. Replace return with print temporarily. What happens to first_price?
