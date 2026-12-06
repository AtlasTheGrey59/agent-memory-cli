#!/usr/bin/env python3
"""Minimal extractor for agent memory blocks."""
import json
import sys
import re

def extract(text: str):
    # Look for the last JSON object in the text
    matches = list(re.finditer(r'\{[^{}]*\}', text, re.DOTALL))
    if not matches:
        return None
    try:
        return json.loads(matches[-1].group())
    except json.JSONDecodeError:
        return None

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: extract.py <file>")
        sys.exit(1)
    with open(sys.argv[1]) as f:
        result = extract(f.read())
    if result:
        print(json.dumps(result, indent=2))
    else:
        print("No memory block found")
