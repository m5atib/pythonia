"""01: Variables store values. Run this file, then change the values below."""

name = "Sam"                  # str: text inside quotes
minutes_per_day = 20          # int: a whole number
days = 7
hours = minutes_per_day * days / 60  # / produces a float (decimal number)
is_learning = True            # bool: True or False

print(f"Hi, {name}!")         # An f-string inserts values inside {braces}.
print(f"That's {hours:.1f} hours of practice this week.")
print(f"Learning Python: {is_learning}")
print("  python  ".strip().title())  # Remove outer spaces, then capitalize.

# Experiments:
# 1. Use your name and a different daily practice time.
# 2. Predict the result of 7 // 2 and 7 % 2, then print both.
# 3. Open exercise.py and build a greeting.
