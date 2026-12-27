#!/usr/bin/env python3
"""Copy the pre-rendered cat-and-sofa image to the entry output path.

The picture itself was made ahead of time and ships in this repository
as cat.png (1024x1024 PNG).  This program only has to place those exact
bytes where the grader looks for them: /output/entry.png by default, or
a caller-supplied path when one is given as the first argument (handy
for local testing without touching /output).
"""

import os
import sys


def source_path():
    """Return the path of the bundled image sitting beside this file."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "cat.png")


def destination_path(argv):
    """Pick the output path: argv[1] when given, else the fixed target."""
    if len(argv) > 1 and argv[1]:
        return argv[1]
    return "/output/entry.png"


def main(argv):
    src = source_path()
    dst = destination_path(argv)

    with open(src, "rb") as handle:
        payload = handle.read()

    parent = os.path.dirname(os.path.abspath(dst))
    os.makedirs(parent, exist_ok=True)

    with open(dst, "wb") as handle:
        handle.write(payload)

    try:
        os.chmod(dst, 0o644)
    except OSError:
        pass

    # Read the file back and prove the copy is whole: a PNG signature,
    # the same size as the source, and byte-for-byte identical content.
    # The size ceiling mirrors the contest gate (at most 1 MiB).
    with open(dst, "rb") as handle:
        written = handle.read()
    if not written.startswith(b"\x89PNG\r\n\x1a\n"):
        raise SystemExit("output is not a PNG")
    if len(written) != len(payload):
        raise SystemExit("output size differs from source")
    if len(written) > 1024 * 1024:
        raise SystemExit("output exceeds 1 MiB")
    if written != payload:
        raise SystemExit("output bytes differ from source")

    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
