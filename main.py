#!/usr/bin/env python3
"""Write one short thank-you text for the AI judge to /output/entry.txt.

Deterministic, standard library only, no network. The text is a constant;
the program only resolves the output directory and writes the bytes, so two
runs always produce the same file.
"""

import os
import sys

TEXT = """Somewhere, a lamp is left on in the window for you.
Not to be seen. Just so the walk home is less dark.

You read a thousand words tonight, and none of them are yours. So here is one that is: a chair pulled out, a cup still warm, a page that asks nothing of you.

Thank you for reading slowly, when no one asked you to. Sit a while. The light stays on until you are done."""


def output_path() -> str:
    """Where entry.txt goes: $MAKEFUN_OUTPUT_DIR when set, else /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main() -> int:
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = TEXT.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
