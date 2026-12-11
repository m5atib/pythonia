def top_total(records):
    if len(records) == 0 : return None
    dict = {}
    for (id, amount) in records:
        dict[id] = dict.get(id,0) + amount

    max_item_key = records[0][0]
    max_item_value = dict[max_item_key]
    dict.pop(max_item_key)

    for key,value in dict.items():
        if value >= max_item_value:
            max_item_value = value
            if key < max_item_key:
                max_item_key = key


    return (max_item_key,max_item_value)



print(top_total([("b", 5), ("a", 3), ("b", 2), ("a", 4)]))
# ("a", 7) — المجموع متساوٍ، و"a" أصغر من "b"

print(top_total([("c", 4), ("a", 1)]))
# ("c", 4)

print(top_total([("z", 0), ("a", 0)]))
# ("a", 0)

print(top_total([]))
# None
