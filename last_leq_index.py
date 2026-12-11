def last_leq_index(nums, limit):
    left = 0
    right = len(nums) - 1
    answer = -1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] <= limit:
            answer = mid
            left = mid + 1
        else:
            right = mid - 1

    return answer




print(last_leq_index([1, 2, 2, 4, 7], 2))   # 2
print(last_leq_index([1, 2, 2, 4, 7], 3))   # 2
print(last_leq_index([1, 2, 2, 4, 7], 0) )  # -1
print(last_leq_index([1, 2, 2, 4, 7], 10))  # 4
print(last_leq_index([], 5)    )           # -1
