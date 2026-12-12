def count_at_least(nums, threshold):
    left = 0
    right = len(nums) - 1
    first = -1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] >= threshold:
            first = mid
            right = mid - 1
        else:
            left = mid + 1

    if first == -1:
        return 0

    return len(nums) - first




print(count_at_least([1, 3, 3, 7], 3))  # 3
# print(count_at_least([1, 2, 2, 3], 3))  # 1
# print(count_at_least([1, 3, 3, 7], 0))  # 4
# print(count_at_least([1, 3, 3, 7], 8))  # 0
# print(count_at_least([], 5))            # 0


#[1, 3, [3], 7] => 3 >= 3 => yes , end=mid , left = mid + 1 , right = right,  if else: end=end, left=

#[1, 3, [3], 7] => 3 <= 3 => yes , start=mid, left = left , right = mid - 1
