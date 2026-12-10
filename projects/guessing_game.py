"""A working game to extend after lesson 4.

Run this file and guess the secret number.

Your challenges (one at a time):
1. Count valid guesses and show the count when the player wins.
2. Limit the player to seven valid guesses.
3. Ask whether to play again.
4. Add easy/hard modes with different number ranges.
"""

import random


def play() -> None:
    secret = random.randint(1, 20)
    print("I'm thinking of a number from 1 to 20. Type q to quit.")

    while True:
        answer = input("Your guess: ").strip().lower()
        if answer == "q":
            print(f"The number was {secret}. See you next time!")
            return

        try:
            guess = int(answer)
        except ValueError:
            print("Please enter a whole number, or q.")
            continue

        if not 1 <= guess <= 20:
            print("Choose a number from 1 to 20.")
        elif guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print("You got it!")
            return


if __name__ == "__main__":
    play()
