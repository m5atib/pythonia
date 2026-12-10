"""Save and load a shopping list using JSON.

save_items(path, ["milk", "bread"]) writes a JSON list to that path.
load_items(path) returns ["milk", "bread"].
load_items(path) returns [] if the file does not exist.

Use UTF-8. Assume the parent directory exists and stored JSON is a list of
strings. Let invalid JSON raise json.JSONDecodeError so the caller can see it.
save_items should return None (no explicit return is needed).
"""

import json
from pathlib import Path


def save_items(path: Path, items: list[str]) -> None:
    raise NotImplementedError("Serialize items with json.dumps and write_text.")


def load_items(path: Path) -> list[str]:
    raise NotImplementedError("Read JSON; handle only FileNotFoundError.")


if __name__ == "__main__":
    # This preview writes only inside the lesson's generated data directory.
    folder = Path(__file__).resolve().parent / "data"
    folder.mkdir(exist_ok=True)
    shopping_path = folder / "shopping.json"
    save_items(shopping_path, ["milk", "bread"])
    print(load_items(shopping_path))
