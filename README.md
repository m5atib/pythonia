# Pythonia — learn Python by doing

Start small: run an example, change it, then solve the exercise without copying
the example. Everything here uses Python's standard library; no packages to install.

## Start in VS Code

1. Open this **pythonia** folder in VS Code.
2. Install the recommended Python extensions when VS Code offers them.
3. Open `main.py` and click **Run Python File** (the triangle at the top right).
4. Open `lessons/01_basics/example.py`, run it, and follow its challenges.
5. Edit `lessons/01_basics/exercise.py`, then run this in the VS Code terminal:

   ```sh
   .venv/bin/python tools/check.py 01
   ```

VS Code is configured to use the `.venv` interpreter created for this project.
If it asks you to choose an interpreter, press `Cmd+Shift+P`, run **Python: Select
Interpreter**, and choose `.venv/bin/python`. Use `F5` to debug the current file;
click beside a line number to set a breakpoint and inspect its variables.

## Your learning path

Spend about 20–30 minutes on each lesson. Take longer when you need to.

| Lesson | What you practice | Exercise |
| --- | --- | --- |
| [01 · Basics](lessons/01_basics/example.py) | Variables, strings, numbers, f-strings | Build a greeting |
| [02 · Conditions](lessons/02_conditions/example.py) | Comparisons, `if`, `elif`, `else` | Calculate a delivery fee |
| [03 · Loops](lessons/03_loops/example.py) | `for`, `range`, accumulating a total | Add the even numbers |
| [04 · Functions](lessons/04_functions/example.py) | Parameters, return values, defaults | Calculate a discounted price |
| [05 · Collections](lessons/05_collections/example.py) | Lists and dictionaries | Summarize expenses by category |
| [06 · Files](lessons/06_files/example.py) | `Path`, JSON, exceptions | Save and load a shopping list |

Each folder has an `example.py` and an `exercise.py`. Read their comments for the
task and expected results. The exercises introduce small functions from lesson 1
so the checker can call your code; lesson 4 explains functions in detail.

The `raise NotImplementedError(...)` lines are placeholders. Replace them with
your code. `return` sends a result back to the caller; `print` only displays it.

After changing an exercise, check just that lesson:

```sh
.venv/bin/python tools/check.py 03
```

Check everything with `.venv/bin/python tools/check.py all`. Unfinished exercises
will fail at first — that's expected. The checker shows which behavior needs work.
You can also use **Terminal → Run Task → Check one lesson** and enter its number.

## Build something useful

After lesson 4, run [the guessing game](projects/guessing_game.py). It already
works; its comments suggest features for you to add.

After lesson 6, try [the expense tracker](projects/expense_tracker.py). It stores
your entries in `projects/data/expenses.json` so they survive between runs.
Follow its challenges to connect what you've learned.

```sh
.venv/bin/python projects/guessing_game.py
.venv/bin/python projects/expense_tracker.py
```

## When you get stuck

- Read the **last line** of the error first, then find your file and line number.
- Print the values you're unsure about, or pause there with a breakpoint.
- Change one thing, run again, and compare what happened with your prediction.
- Ask for a hint using the lesson number, your code, and the actual error.

Keep a few notes in [LEARNING_LOG.md](LEARNING_LOG.md). Explaining a mistake in
your own words helps it stick.

## Recreate the environment later

On macOS/Linux, run `python3 -m venv .venv`. On Windows, run `py -m venv .venv`
and replace `.venv/bin/python` in commands above with `.venv\Scripts\python.exe`.
Python 3.11 or newer is sufficient. Activating the environment is optional because
these commands call its interpreter directly.
