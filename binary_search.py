

def binary_search(nums, target):

    if (len(nums) == 0):
        return -1

    left= 0
    right = len(nums) - 1



    while left <= right:
        mid = (left + right) // 2
        if (nums[mid] == target):
            return mid
        elif (nums[mid]< target):
            left = mid + 1
        else:
            right = mid - 1


    return -1




print(binary_search([2, 5, 8, 12, 16, 23, 38], 23))  # 5
print(binary_search([2, 5, 8, 12, 16, 23, 38], 10))  # -1
print(binary_search([2, 5, 8], 2))                    # 0
print(binary_search([2, 5, 8], 8))                    # 2
print(binary_search([], 4))                          # -1
print(binary_search([7], 7))                         # 0
print(binary_search([7], 3))                         # -1
