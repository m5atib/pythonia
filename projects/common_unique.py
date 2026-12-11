def common_unique(a, b):


    result = []
    i = 0
    j = 0

    while i < len(a) and j < len(b):
        if a[i] == b[j]  :
            if len(result) == 0:
                result.append(a[i])
            elif result and result[-1] != a[i]:
                result.append(a[i])
            i += 1
            j += 1

        elif a[i] < b[j]:
            i += 1
            pass

        elif b[j] < a[i]:
            j += 1

    return result



print(common_unique([1, 2, 2, 4, 7], [2, 2, 3, 4, 4]))
# [2, 4]

print(common_unique([1, 3], [2, 4]))
# []

print(common_unique([], [1, 2]))
# []

print(common_unique([5, 5], [5, 5, 5]))
print(common_unique([1,1,5,5], [3,3,4, 5, 5]))
# [5]
