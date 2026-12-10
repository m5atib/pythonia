"""03: Loops repeat work. An accumulator keeps a running total."""

total = 0
for number in range(1, 6):  # Start at 1; stop BEFORE 6.
    total += number        # Short for: total = total + number
    print(f"Added {number}; total is now {total}")

print("Even numbers:")
for number in range(1, 11):
    if number % 2 == 0:     # % is the remainder after division.
        print(number)

# Experiments:
# 1. Change the first range to include 10.
# 2. Print odd numbers instead of even numbers.
# 3. Count backward using range(5, 0, -1).
