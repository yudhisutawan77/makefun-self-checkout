"""Self-checkout entry writer.

Writes one funny line in the voice of a smug, judgmental self-checkout
machine to the entry file the grader reads.
"""

import os

ENTRY_TEXT = (
    "Twelve yoghurts, no spoon, no shame \u2014 "
    "I've seen vending machines make better life choices."
)


def resolve_output_path():
    """Resolve where entry.txt goes.

    Priority: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
    -> /output/entry.txt -> ./entry.txt (last resort).
    """
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out) or entry_out.endswith(os.sep):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    makefun_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if makefun_dir:
        return os.path.join(makefun_dir, "entry.txt")
    return "/output/entry.txt"


def main():
    """Write the entry text, falling back to ./entry.txt if needed."""
    text = ENTRY_TEXT
    path = resolve_output_path()
    try:
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
