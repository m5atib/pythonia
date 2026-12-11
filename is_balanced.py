


def is_balanced(text):
    stack = []
    pairs = {")": "(", "]": "[", "}": "{"}
    closed= set(pairs.keys())
    opened = set(pairs.values())

    if text == "":
        return True

    if len(text) % 2 != 0:
        return False

    if (text[0] in closed) or (text[-1] in opened):
        return False


    for char in text:
        if char in opened:
            stack.append(char)
        elif char in closed:
            if  not stack  or stack[-1] != pairs[char]:
                return False
            stack.pop()

    return len(stack) == 0

print(is_balanced("([{}])"))  # True
print(is_balanced("()[]{}"))  # True
print(is_balanced("([)]") )   # False: ترتيب الإغلاق غلط
print(is_balanced("]"))       # False: إغلاق بدون فتح
print(is_balanced("((") )     # False: فتح بدون إغلاق
print(is_balanced("") )       # True
print(is_balanced("())(()"))
