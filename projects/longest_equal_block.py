def longest_equal_block(nums):

    length = len(nums)

    if length == 0: return (-1,0)

    i = 0
    count = 0
    best = [-1,0]
    while i < (length - 1):

        start = i
        count = 1
        while (i< length -1) and nums[i] == nums[i+1]:
            count+=1
            i+=1

        best = (start, count) if count > best[1] else best


        i+=1

    return best




print(longest_equal_block([4, 4, 2, 2, 2, 7, 7]))  # (2, 3)
print(longest_equal_block([5, 5, 1, 1]))            # (0, 2)
print(longest_equal_block([9, 3, 8]))               # (0, 1)
print(longest_equal_block([]))                      # (-1, 0)
