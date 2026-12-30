"""A tiny to-do list: python todo.py add "Buy milk" | list"""
import json
import sys
from pathlib import Path

FILE = Path("todo.json")


def load():
    return json.loads(FILE.read_text()) if FILE.exists() else []


def add(text):
    FILE.write_text(json.dumps([*load(), {"text": text}]))


def lines():
    return [f"{n}. {item['text']}" for n, item in enumerate(load(), 1)]


if __name__ == "__main__":
    if sys.argv[1:2] == ["add"] and len(sys.argv) == 3:
        add(sys.argv[2])
    elif sys.argv[1:] == ["list"]:
        print("\n".join(lines()))
    else:
        sys.exit(__doc__)
