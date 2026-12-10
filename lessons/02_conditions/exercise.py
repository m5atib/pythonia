"""Return the delivery fee (do not add it to the order total).

Orders of 100 or more: 0. Otherwise, members pay 3 and others pay 7.
Free delivery takes priority over membership. Assume a nonnegative order total.

delivery_fee(100, False) -> 0
delivery_fee(50, True) -> 3
delivery_fee(50, False) -> 7
"""


def delivery_fee(order_total: float, is_member: bool) -> int:
    raise NotImplementedError("Choose a fee using if / elif / else.")


if __name__ == "__main__":
    print(delivery_fee(50, True))
