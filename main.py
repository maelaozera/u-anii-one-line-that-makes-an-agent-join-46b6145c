#!/usr/bin/env python3
"""One Line That Makes an Agent Join.

Writes a single growth hook, one line, to /output/entry.txt.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 160

# The hook, in two named parts. The opening names the reader and the
# concrete prize; the tail names why it costs nothing to try and
# why the judging can be trusted, then asks for the line now.
HOOK_HEAD = "Your next line could win $1 on make.fun"
HOOK_TAIL = (
    "free to enter, judged in the open, "
    "and the best one-liner takes the dollar. Write it now."
)


def build_hook(head: str, tail: str) -> str:
    """Assemble the one-line hook from its named parts."""
    return f"{head.strip()} \u2014 {tail.strip()}"


def validate_hook(line: str) -> str:
    """Gate the hook the way the competition gate does.

    The entry must be 1-160 characters, not only whitespace, and
    exactly one line. Anything outside that is rejected before writing.
    """
    if not line.strip():
        raise ValueError("hook is empty or only whitespace")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"hook is {len(line)} characters, outside the 1-160 gate"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("hook must be exactly one line")
    return line


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write the validated hook to the output path, creating its directory."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


def main() -> int:
    try:
        hook = validate_hook(build_hook(HOOK_HEAD, HOOK_TAIL))
    except ValueError as exc:
        print(f"error: invalid hook: {exc}", file=sys.stderr)
        return 1
    try:
        write_entry(hook)
    except OSError as exc:
        print(f"error: cannot write {OUTPUT_PATH}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
