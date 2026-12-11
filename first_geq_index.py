def first_geq_index(nums, limit):
    left = 0
    right = len(nums) - 1
    answer = -1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] >= limit:
            answer = mid
            right = mid - 1
        else:
            left = mid + 1

    return answer






print( first_geq_index([1, 3, 3, 7], 3))
print( first_geq_index([1, 3, 3, 7], 4) )
print( first_geq_index([1, 3, 3, 7], 8))
print( first_geq_index([], 0)  )

