"""Return a greeting after trimming spaces and title-casing the name.

greet("  sam  ") -> "Hello, Sam!"
greet("alex smith") -> "Hello, Alex Smith!"
greet("   ") -> "Hello, friend!"

A function is a reusable piece of code. `name` is its input. Write your code
indented below `def`, and use `return` to send the finished text back.
For a blank name, use "friend". You'll explore `if` in the next lesson;
for now you can use `clean_name = name.strip().title() or "friend"`.
"""


def greet(name: str) -> str:
    # Replace this line with your solution.
    raise NotImplementedError("Build your greeting here.")


if __name__ == "__main__":
    print(greet("  sam  "))
