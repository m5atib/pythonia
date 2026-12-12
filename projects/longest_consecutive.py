def longest_consecutive(nums):
    if len(nums) == 0: return 0

    ordered_set = set(nums)
    ordered = sorted(ordered_set ,reverse=True) # nlogn


    if len(ordered) == 1: return 1

    count = 0
    for i in range(len(ordered) - 1):
        if ordered[i] - ordered[i+1] == 1: count+=1

    return count + 1



print(longest_consecutive([8, 1, 3, 2, 2, 10]))  # 3: القيم 1،2،3
print(longest_consecutive([8, 1, 3, 2, 2, 1, 4, 17 , 5]))
print(longest_consecutive([5, 5, 5]))             # 1
print(longest_consecutive([-2, -1, 0, 4]))        # 3
print(longest_consecutive([]))                    # 0
