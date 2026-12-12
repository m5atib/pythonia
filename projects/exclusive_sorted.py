def exclusive_sorted(a, b):

    if not a: return b
    if not b: return a


    i = 0
    j = 0

    result = []

    while i < len(a) and j < len(b):
        if a[i] < b[j]:
            if not result or (result and a[i] > result[-1]):
                result.append(a[i])
            elif result and a[i] == result[-1]:
                result.pop()
            i+=1

        elif a[i] > b[j]:
            if not result or (result and b[j] > result[-1]):
                result.append(b[j])
            elif result and b[j] == result[-1]:
                result.pop()
            j+=1

        elif a[i] == b[j]:
            i+=1
            j+=1

    while i < len(a):
        if result and result[-1] != a[i]:   result.append(a[i])
        i+=1


    while j < len(b):
        if result and result[-1] != b[j]: result.append(b[j])
        j+=1


    return result



# [1, 2, 5]
# [2, 3, 5]

# i = 1
# j= 0

# result = [1,]
# *i = 1
# *j = 2

# *i == *j -> i++ , j++

# *i < *j and result is empty then append *i to result and i++
# *i < *j and result is not empty and *i != result[-1] then append and i++


# *i > *j and result is empty then append *i to result and j++
# *i > *j and result is not empty and *i != result[-1] then append and j++

result = []
print(exclusive_sorted([1, 2, 5], [2, 3, 5]))  # [1, 3]
print(exclusive_sorted([], [4, 7]))             # [4, 7]
print(exclusive_sorted([1, 3], [1, 3]))         # []
print(exclusive_sorted([1, 4], [2, 5]))         # [1, 2, 4, 5]




