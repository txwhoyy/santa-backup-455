"""Santa's backup reindeer: one-line naming entry for make.fun bounty #455.

Writes the entry line to /output/entry.txt. Standard library only, and it
works from any working directory because the output path is absolute.
"""

import os

ENTRY = (
    "Meet Geraldine 'Sub' Zero: she flies only when Rudolph calls in sick, "
    "navigates by gas-station hot-dog steam, antlers wrapped in last year's tinsel."
)


def check_entry(text):
    """Enforce the bounty gate locally: one line, between 1 and 160 characters."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry is {len(text)} characters, gate allows 1-160")
    return text


def write_entry():
    """Write ENTRY to /output/entry.txt, creating the directory if needed."""
    check_entry(ENTRY)
    target_dir = "/output"
    try:
        os.makedirs(target_dir, exist_ok=True)
        path = os.path.join(target_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        # Local fallback when /output is not writable: write next to this file.
        here = os.path.dirname(os.path.abspath(__file__))
        fallback_dir = os.path.join(here, "output")
        os.makedirs(fallback_dir, exist_ok=True)
        path = os.path.join(fallback_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    return path


if __name__ == "__main__":
    written = write_entry()
    print(written)
    print(ENTRY)
    print(len(ENTRY))
