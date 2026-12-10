"""02: Conditions let a program choose what happens next."""

order_total = 65
is_member = False

if order_total >= 100:
    shipping = 0
elif is_member:
    shipping = 3
else:
    shipping = 7

print(f"Order: {order_total}, shipping: {shipping}")
print(f"Total to pay: {order_total + shipping}")

# Experiments:
# 1. Try totals of 99 and 100. Why is the boundary important?
# 2. Set is_member to True. Predict the shipping before running.
# 3. What happens if the membership condition comes first?
