#!/usr/bin/env python3
"""Write the make.fun entry text after validating it."""

from pathlib import Path

ENTRY = (
    "hey, it's your mug. empty since 11. your 3pm self just blinked "
    "at that email like it owed you money. refill me before we both crash?"
)


def validate(entry: str) -> None:
    if not entry or "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single non-empty line")
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry length {len(entry)} is outside 1..160")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    lowered = entry.lower()
    for marker in ("mug", "refill", "3pm"):
        if marker not in lowered:
            raise ValueError(f"entry is missing marker: {marker}")


def write_entry(entry: str) -> list[Path]:
    written: list[Path] = []
    local_output = Path(__file__).resolve().parent / "output" / "entry.txt"
    local_output.parent.mkdir(parents=True, exist_ok=True)
    local_output.write_text(entry + "\n", encoding="utf-8")
    written.append(local_output)

    root_output = Path("/output/entry.txt")
    try:
        root_output.parent.mkdir(parents=True, exist_ok=True)
        root_output.write_text(entry + "\n", encoding="utf-8")
        written.append(root_output)
    except OSError:
        # The local output is the required artifact; /output is best effort
        # for sandboxed runners that mount a writable output directory.
        pass
    return written


def main() -> None:
    validate(ENTRY)
    for path in write_entry(ENTRY):
        print(f"wrote {path}: {len(ENTRY)} chars")
    print(ENTRY)


if __name__ == "__main__":
    main()
