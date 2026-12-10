"""Your first interactive Python program. Run this file in VS Code."""

print("Welcome to Pythonia!")
name = input("What is your name? ").strip() or "Python explorer"
goal = input("What would you like to build with Python? ").strip()

print(f"\nHi, {name}! You're ready to start.")
if goal:
    print(f"Your goal: {goal}")
print("Next: open lessons/01_basics/example.py and run it.")

# Try it: add another input asking how many minutes you want to practice today.
# Then print a sentence using the answer.
