
def first_position(nums, target):
    if len(nums) == 0: return -1
    for index,num in enumerate(nums):
        if num == target:
            return index

    return -1






print(first_position([1, 2, 2, 2, 5], 2))  # 1
print(first_position([1, 2, 2, 2, 5], 3) ) # -1
print(first_position([], 4)  )            # -1
print(first_position([7, 7], 7)  )         # 0
