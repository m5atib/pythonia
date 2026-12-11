

def has_duplicate(nums):
    ordered_nums = sorted(nums)
    for i in range(len(ordered_nums) - 1):
        if ordered_nums[i] == ordered_nums[i + 1]:
            return True
    return False


print(has_duplicate([4, 1, 4, 2]))  # True
print(has_duplicate([3, 1, 2]))     # False
print(has_duplicate([]))           # False
print(has_duplicate([7]))          # False


def has_duplicate_set(nums):
    seen = set()

    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False


print(has_duplicate_set([4, 1, 4, 2]))  # True
print(has_duplicate_set([3, 1, 2]))     # False
print(has_duplicate_set([]))           # False
print(has_duplicate_set([7]))          # False
