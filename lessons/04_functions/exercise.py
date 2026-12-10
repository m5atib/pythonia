"""Return the price after a percentage discount, rounded to two decimals.

discounted_price(80, 25) -> 60.0
discounted_price(19.99, 10) -> 17.99
discounted_price(30) -> 30.0 (the default discount is zero)

Assume price >= 0 and 0 <= discount_percent <= 100.
Hint: round(value, 2) rounds a number to two decimal places.
"""


def discounted_price(price: float, discount_percent: float = 0) -> float:
    raise NotImplementedError("Calculate the discount and return the final price.")


if __name__ == "__main__":
    print(discounted_price(80, 25))
