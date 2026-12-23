#!/usr/bin/env python3
"""Write one line of comedy: a 3 PM text from an empty desk mug.

Deterministic, standard library only. Validates that the entry is a
single line of 1 to 160 characters before writing it.
"""

from pathlib import Path

ENTRY = (
    "hey, it's your mug. empty since 11. your 3pm self just blinked "
    "at that email like it owed you money. refill me before we both crash?"
)

MAX_CHARS = 160


def validate(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1 to {MAX_CHARS} characters, got {len(entry)}"
        )


def write_entry(entry: str) -> list[Path]:
    written = []
    targets = [Path("output/entry.txt"), Path("/output/entry.txt")]
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(entry + "\n", encoding="utf-8")
            written.append(target)
        except OSError:
            # The absolute path is only writable in some sandboxes;
            # the relative output path is the required one.
            if target == targets[0]:
                raise
    return written


def main() -> None:
    validate(ENTRY)
    written = write_entry(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} characters, written to {', '.join(str(p) for p in written)})")


if __name__ == "__main__":
    main()
