def last_leq_index(nums, limit):
    length = len(nums)
    if length == 0 : return -1

    left = 0
    right = length - 1

    while left <= right:
        mid = (left + right) // 2
        if nums[mid] <= limit:
            pos = mid
            while pos <= right and nums[pos] <= limit :
                pos += 1
            return pos - 1

        if nums[mid] > limit:
            left = mid + 1

    return -1




print(last_leq_index([1, 2, 2, 4, 7], 2))   # 2
print(last_leq_index([1, 2, 2, 4, 7], 3))   # 2
print(last_leq_index([1, 2, 2, 4, 7], 0) )  # -1
print(last_leq_index([1, 2, 2, 4, 7], 10))  # 4
print(last_leq_index([], 5)    )           # -1
