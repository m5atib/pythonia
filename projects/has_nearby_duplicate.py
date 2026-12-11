def has_nearby_duplicate(nums, k):
    dict = {}

    for index, num in enumerate(nums):

        dict[num] =    dict.get(num,0) + 1


    for num, obj in dict.items():
        if obj.count < 2: pass
        pos = obj.i + 1
        offset = 1
        while pos < len(nums):
            if nums[pos] == num:
                if offset == k:
                    return True
            offset = offset + 1
            pos = pos + 1

    return False







has_nearby_duplicate([4, 1, 4], 2)  # True
# الفهرسان 0 و2، والمسافة 2

has_nearby_duplicate([4, 1, 4], 1)  # False

has_nearby_duplicate([1, 2, 3, 1, 2, 3], 2)  # False

has_nearby_duplicate([7, 7], 1)  # True

has_nearby_duplicate([], 3)  # False
