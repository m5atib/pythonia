def first_unique_index(nums):

    dict = {}

    for item in nums:
        dict[item] = dict.get(item,0)+1


    for index,item in enumerate(nums):
        if dict[item] == 1:
            return index

    return -1




print(first_unique_index([7, 3, 7, 2, 3, 8]) ) # 3
# القيمة 2 عند الفهرس 3 هي أول قيمة غير مكرّرة

print(first_unique_index([4, 4, 9, 9]))  # -1
print(first_unique_index([]))            # -1
print(first_unique_index([5]) )          # 0
