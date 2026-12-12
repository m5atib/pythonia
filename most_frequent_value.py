def most_frequent_value(nums):
    if len(nums) == 0 : return None
    if len(nums) == 1: return nums[0]
    counts = {}

    for num in nums:
        counts[num] = counts.get(num,0) + 1

    featred_key = nums[0]
    best_value = counts[featred_key]

    for key,value in counts.items():
        if value > best_value:
            featred_key = key
            best_value = value

        if value == best_value:
            featred_key = min(key, featred_key)


    return featred_key




# we will use counts to calcuate the repeated items
# so then we will have like this countsionarly for example :
# {4: 2, 2:2, 7: 1}
# then let's get the min key that has max value

print(most_frequent_value([4, 2, 4, 2, 7]))  # 2
print(most_frequent_value([8, 8, 3]))        # 8
print(most_frequent_value([-1, 0, -1, 0]))   # -1
print(most_frequent_value([9]))             # 9
print(most_frequent_value([]))              # None
