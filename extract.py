#!/usr/bin/env python3
"""Extract the last balanced JSON object from an agent response."""
import json
import sys

def extract(text: str):
    start = None
    depth = 0
    in_string = False
    escape = False
    last = None
    for i, ch in enumerate(text):
        if in_string:
            if escape:
                escape = False
            elif ch == "\\":
                escape = True
            elif ch == '"':
                in_string = False
            continue
        if ch == '"':
            in_string = True
        elif ch == "{":
            if depth == 0:
                start = i
            depth += 1
        elif ch == "}" and depth:
            depth -= 1
            if depth == 0 and start is not None:
                candidate = text[start:i + 1]
                try:
                    last = json.loads(candidate)
                except json.JSONDecodeError:
                    pass
                start = None
    return last

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: extract.py <file>")
        sys.exit(1)
    with open(sys.argv[1]) as f:
        result = extract(f.read())
    if result is None:
        print("No memory block found")
        sys.exit(1)
    print(json.dumps(result, indent=2))
