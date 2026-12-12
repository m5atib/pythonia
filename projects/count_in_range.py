def count_in_range(nums, low, high):
    length = len(nums)
    if length == 0: return 0

    left = 0
    right = length - 1


    while left <= right:
        mid = (left + right) // 2




    return right - left + 1



print(count_in_range([1, 2, 2, 4, 7], 2, 4))   # 3
print(count_in_range([1, 2, 2, 4, 7], 3, 6))   # 1
print(count_in_range([1, 2, 2, 4, 7], 8, 10))  # 0
print(count_in_range([], 0, 5))                 # 0




[1, 2, 2, 4, 7]

[1, 2, [2], 4, 7]

left = 0
right = 4/ 3
mid = 1

2<= 2 <= 4
