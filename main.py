#!/usr/bin/env python3
"""Pitch a Game in One Line — make.fun bounty u-shino-pitch-a-game-in-one-line-a0014c57.

The pitch: FOLDWARD is a game about a postman in a paper world who
folds the terrain itself — creasing mountains flat to walk over them,
then unfolding a pocketed river to flood the road behind him. The
one-line hook is the verb "fold": the world is the mechanic.

Writes exactly one original one-line game pitch to /output/entry.txt.
Python 3.13, standard library only, no network, no randomness:
the same bytes are written on every run.
"""

import hashlib
import pathlib

ENTRY = "FOLDWARD: a postman in a paper world creases mountains flat to walk over them, then unfolds a pocketed river to flood the road behind him."

MAX_LENGTH = 140


def verify_entry(text: str) -> None:
    """Check the pitch obeys the one-line format before it is written.

    Raises AssertionError with a clear message on the first failure:
    the entry must be 1-140 characters, a single line, and not only
    white space.
    """
    assert 1 <= len(text) <= MAX_LENGTH, (
        f"entry is {len(text)} chars, must be 1-{MAX_LENGTH}"
    )
    assert "\n" not in text and "\r" not in text, (
        "entry must be a single line (no newline characters)"
    )
    assert text.strip(), "entry must not be only white space"


def verify_round_trip(path: pathlib.Path, text: str) -> bytes:
    """Read the written file back and confirm it is byte-exact.

    Returns the bytes read so the caller can report length and hash.
    """
    written = path.read_bytes()
    assert written == text.encode("utf-8"), (
        "written bytes differ from entry"
    )
    return written


def main() -> None:
    verify_entry(ENTRY)

    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

    written = verify_round_trip(out, ENTRY)
    print(f"wrote {len(written)} bytes / {len(ENTRY)} chars to {out}")
    print(f"sha256: {hashlib.sha256(written).hexdigest()}")


if __name__ == "__main__":
    main()
