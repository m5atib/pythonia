

def insertion_index(nums, value):
    length = len(nums)
    if length == 0: return 0

    left = 0
    right = length - 1

    last = -1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] <= value:
            last = mid
            left = mid + 1

        if nums[mid] > value :
            right = mid - 1


    return last + 1

# let's use binary search for this case if it will work or not
# while left less than or equals right -> find the mid and mid value and check if nums[mid] is
# for example #1
# left = 0 , right = 3
# mid = 0+3//2 = 1, nums[mid] = 3
# mid = 1+3//2 = 2, nums[mid] = 3
# nums[mid]  > value ->   right = mid - 1 , left as it is
# nums[mid]  <= value ->  left = mid + 1, right as it is

print(insertion_index([1, 3, 3, 7], 3))  # 3
print(insertion_index([1, 3, 3, 7], 4))  # 3
print(insertion_index([1, 3, 3, 7], 0))  # 0
print(insertion_index([1, 3, 3, 7], 9))  # 4
print(insertion_index([], 5))            # 0
