"""Balanced brackets checker.

Reads /input/cases.json (JSON array of strings), writes /output/result.json
(JSON array of booleans, same order). Brackets are (), [], {}; all other
characters are ignored. Empty string is balanced.
"""
import json
import os

PAIRS = {")": "(", "]": "[", "}": "{"}
OPEN = set("([{")


def is_balanced(s):
    stack = []
    for ch in s:
        if ch in OPEN:
            stack.append(ch)
        elif ch in PAIRS:
            if not stack or stack.pop() != PAIRS[ch]:
                return False
    return not stack


def main():
    with open("/input/cases.json", encoding="utf-8") as f:
        cases = json.load(f)
    results = [is_balanced(s) for s in cases]
    os.makedirs("/output", exist_ok=True)
    with open("/output/result.json", "w", encoding="utf-8") as f:
        json.dump(results, f)


if __name__ == "__main__":
    main()
