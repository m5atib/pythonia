def cancel_pairs(text):
    stack = []

    for char in text:
        if len(stack) and char == stack[-1]:
            stack.pop()
            continue

        stack.append(char)



    return "".join(stack)



print(cancel_pairs("abbaca"))  # "ca"
print(cancel_pairs("abba"))    # ""
print(cancel_pairs("abca"))    # "abca"
print(cancel_pairs(""))        # ""

