
def has_overlap(intervals):
    length = len(intervals)
    if length < 2: return False

    ordered = sorted(intervals)

    for index in range(length - 1):
        current = ordered[index]
        next = ordered[index+1]

        currentEnd= current[1]
        nextStart = next[0]

        if nextStart < currentEnd:
            return True

    return False




print(has_overlap([(8, 11), (1, 4), (3, 6)]) ) # True
print(has_overlap([(1, 3), (3, 5)])   )        # False
print(has_overlap([(1, 10), (4, 6)])    )      # True
print(has_overlap([])             )            # False
print(has_overlap([(2, 7)])   )                # False
