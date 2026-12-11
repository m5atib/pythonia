
def count_occurrences(nums, target):

    length = len(nums)
    start = 0
    end = length

    seen = 0
    while start < end:
        mid = (start+end) // 2
        if nums[mid] == target:
            seen+=1
            left = mid - 1
            right = mid + 1


            while left >= 0 and nums[left] == target:
                seen+=1
                left-=1


            while right < length and nums[right] == target:
                seen+=1
                right+=1

            return seen

        if target < nums[mid] :
            end = mid - 1

        if target > nums[mid]:
            start = mid + 1

    return seen


print(count_occurrences([1, 2, 2, 2, 5], 2)) # 3
print(count_occurrences([1, 2, 2, 2, 5], 3))  # 0
print(count_occurrences([], 4)         )     # 0
print(count_occurrences([7, 7], 7)     )      # 2
