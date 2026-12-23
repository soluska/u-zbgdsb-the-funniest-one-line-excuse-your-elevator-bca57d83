#!/usr/bin/env python3
"""Write a one-line elevator excuse to the entry output file."""

import os
import sys
import tempfile

LINE = (
    "I stopped between 7 and 8 because the man from 9 keeps stabbing "
    "Close Door at people still walking in, and even a machine has a "
    "breaking point: this one."
)


def validate(line):
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if not 1 <= len(line) <= 160:
        raise ValueError("entry must be between 1 and 160 characters")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing space")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if "\t" in line:
        raise ValueError("entry must not contain tabs")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if "http://" in line or "https://" in line or "www." in line:
        raise ValueError("entry must not contain a URL")
    if "#" in line:
        raise ValueError("entry must not contain a hashtag")
    # Invisible formatting characters (zero-width spaces/joiners, bidi
    # controls, word joiner, BOM) render as nothing but still count toward
    # the limit and can hide content in an otherwise plain-looking line.
    invisible = (
        set(range(0x200B, 0x2010))  # zero-width space .. right-to-left mark
        | set(range(0x202A, 0x202F))  # bidi embedding/override controls
        | {0x2060, 0xFEFF}  # word joiner, byte order mark
    )
    for char in line:
        if ord(char) < 32 or ord(char) == 127:
            raise ValueError("entry must not contain control characters")
        if ord(char) in invisible:
            raise ValueError("entry must not contain invisible characters")


def main():
    validate(LINE)
    if os.path.isdir("/output"):
        target = "/output/entry.txt"
    else:
        target = os.path.join(os.getcwd(), "entry.txt")

    directory = os.path.dirname(target) or "."
    fd, temporary = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")
        # mkstemp creates the file mode 600; the grader reads the output
        # as a different user, so make it world-readable before replacing.
        os.chmod(temporary, 0o644)
        os.replace(temporary, target)
    except BaseException:
        try:
            os.unlink(temporary)
        except OSError:
            pass
        raise

    print(LINE)
    print(f"{len(LINE)} characters -> {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
