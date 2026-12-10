
def two_sum(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                print([i, j])



two_sum([3, 2, 4], 6)  # [1, 2]
two_sum([3, 3], 6)     # [0, 1]
two_sum([1, 2], 10)    # None


def two_sum_complementary(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            print([seen[complement], i])
            return
        seen[num] = i
    print(None)


two_sum_complementary([3, 2, 4], 6)  # [1, 2]
two_sum_complementary([3, 3], 6)     # [0, 1]
two_sum_complementary([1, 2], 10)    # None
