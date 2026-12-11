def merge_ranges(intervals): #[1, 10], [3, 6]
    leng = len(intervals)
    if leng < 2: return intervals

    ordered = sorted(intervals) #[[1, 3], [2, 5], [6, 8], [8, 10]]
    result = [ordered[0]] #[[1, 3]]

    i = 1

    while i < leng:
        last_in_stack = result[-1]
        current = ordered[i]

        if last_in_stack[1] >= current[0]:
            result[-1] = [min(last_in_stack[0], current[0]), max(current[1], last_in_stack[1])]

        else:
            result.append(current)

        i +=1

    return result

print(merge_ranges([[6, 8], [1, 3], [2, 5], [8, 10]]))
# [[1, 5], [6, 10]]
print("________________________")

print(merge_ranges([[1, 2], [2, 4]]))
# [[1, 4]]
print("________________________")

print(merge_ranges([[1, 10], [3, 6]]))
# [[1, 10]]
print("________________________")

print(merge_ranges([]))
# []
print("________________________")
