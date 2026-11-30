"""spec_check.py - a quick check for specs written for AI coding agents.

It looks for three things:
  1. Missing parts: the seven sections a good spec should have.
  2. Fuzzy words: phrases that sound clear but leave choices open.
  3. Length: specs that are too long for an agent to follow well.

Usage:
    python tools/spec_check.py path/to/spec.md [--max-words 1000]

Exit code is 1 if any of the seven parts is missing, so you can use it in CI.
Only the Python standard library is needed.
"""

import argparse
import re
import sys
from pathlib import Path

# Each part of a spec, and heading words that count as that part.
PARTS = {
    "Goal": ["goal"],
    "Success checks": ["success", "acceptance"],
    "Rules that must never break": ["never break", "invariant", "must not break", "rules"],
    "Boundaries": ["boundar", "scope"],
    "Finish line": ["finish", "definition of done", "done"],
    "Background notes": ["background", "notes", "prior art", "context"],
    "Open questions": ["open question", "unknown"],
}

# Words that usually hide a decision. Each one should be replaced
# by a number, an example, or a named rule.
FUZZY = [
    "fast", "quick", "properly", "appropriately", "as needed", "user-friendly",
    "intuitive", "nice", "modern", "clean", "robust", "simple", "better",
    "improve", "usual", "normal", "standard", "best practice", "etc",
    "and so on", "important", "reasonable", "good enough", "fast enough",
]


def find_headings(text):
    """Return all Markdown heading titles in lower case."""
    return [m.group(1).strip().lower() for m in re.finditer(r"^#{1,6}\s+(.+)$", text, re.M)]


def check_parts(headings):
    """Return the names of spec parts that have no matching heading."""
    missing = []
    for part, keys in PARTS.items():
        if not any(key in h for h in headings for key in keys):
            missing.append(part)
    return missing


def check_fuzzy(text):
    """Yield (line number, word, line) for each fuzzy word found."""
    in_comment = False
    for number, line in enumerate(text.splitlines(), start=1):
        if "<!--" in line:
            in_comment = True
        if not in_comment and not line.lstrip().startswith("#"):
            for word in FUZZY:
                if re.search(rf"\b{re.escape(word)}\b", line, re.I):
                    yield number, word, line.strip()
        if "-->" in line:
            in_comment = False


def main():
    parser = argparse.ArgumentParser(description="Check a spec for missing parts and fuzzy words.")
    parser.add_argument("spec", type=Path, help="path to the spec Markdown file")
    parser.add_argument("--max-words", type=int, default=1000, help="warn above this many words")
    args = parser.parse_args()

    text = args.spec.read_text(encoding="utf-8")
    words = len(re.findall(r"\b\w+\b", re.sub(r"<!--.*?-->", "", text, flags=re.S)))
    missing = check_parts(find_headings(text))
    fuzzy = list(check_fuzzy(text))

    print(f"Spec: {args.spec}  ({words} words)\n")

    if missing:
        print("Missing parts:")
        for part in missing:
            print(f"  [ ] {part}")
    else:
        print("All seven parts are present.")

    if fuzzy:
        print("\nFuzzy words (replace with a number, an example, or a named rule):")
        for number, word, line in fuzzy:
            print(f"  line {number}: '{word}' -> {line}")
    else:
        print("No fuzzy words found.")

    if words > args.max_words:
        print(f"\nThis spec has {words} words. Try to cut it below {args.max_words}.")

    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
