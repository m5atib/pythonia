

def same_after_backspaces(a, b):

    i = 0
    a_stack = []
    b_stack = []


    while i < len(a):
        if a[i] == "#" and len(a_stack):
            a_stack.pop()

        if (a[i] != "#"):
            a_stack.append(a[i])
        i+=1

    i = 0
    while i < len(b):
        if b[i] == "#" and len(b_stack):
            b_stack.pop()

        if (b[i] != "#"):
             b_stack.append(b[i])
        i+=1

    a_str = "".join(a_stack)

    b_str = "".join(b_stack)

    print("a_str",a_str, "b_str", b_str)
    return a_str == b_str




print(same_after_backspaces("ab#c", "ad#c"))  # True  => ac
print(same_after_backspaces("a##c", "#c"))    # True
print(same_after_backspaces("a#c", "b") )     # False
print(same_after_backspaces("", "###") )     # True
