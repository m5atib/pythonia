"""06: Save data as JSON and handle a missing file with try / except."""

import json
from pathlib import Path

# A path based on this file works no matter which directory you run it from.
data_dir = Path(__file__).resolve().parent / "data"
data_dir.mkdir(exist_ok=True)
path = data_dir / "example_notes.json"

try:
    notes = json.loads(path.read_text(encoding="utf-8"))
except FileNotFoundError:
    notes = []

notes.append("Today I practiced reading and writing files.")
path.write_text(json.dumps(notes, indent=2), encoding="utf-8")
print(f"Saved {len(notes)} note(s) to {path}")
print(notes)

# Experiments:
# 1. Run this twice. Why does the list grow?
# 2. Open data/example_notes.json and inspect it.
# 3. Delete that generated file and run again.
# Invalid JSON raises json.JSONDecodeError; it is different from a missing file.
