"""Return the sum of even integers from 1 through limit, including limit.

sum_even(6) -> 12, because 2 + 4 + 6 = 12
sum_even(5) -> 6
sum_even(0) -> 0

Assume limit is a nonnegative integer. Use a for loop and a running total.
Watch where you indent `return`: returning inside the loop stops it early!
"""


def sum_even(limit: int) -> int:
    raise NotImplementedError("Loop over numbers and add the even ones.")


if __name__ == "__main__":
    print(sum_even(6))
