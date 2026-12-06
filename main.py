"""Write one excuse one-liner to /output/entry.txt (stdlib only).

Writes to $MAKEFUN_OUTPUT_DIR/entry.txt when set, otherwise to
/output/entry.txt, as the make.fun sandbox expects. Deterministic.
"""

import os

LINE = (
    "The backup's fine — I just need ten minutes and the password "
    "to the backup server, which was... in the database."
)


MAX_CHARS = 140  # competition gate: entry.txt must be 1..140 characters


def validate(line: str) -> None:
    """Fail loudly if the line ever drifts outside the entry gate."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, gate is 1..{MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and compare bytes so a truncated or re-encoded write
    # can never silently reach the judge.
    with open(path, "rb") as f:
        if f.read() != LINE.encode("utf-8"):
            raise IOError("entry.txt does not match the intended line byte-for-byte")


if __name__ == "__main__":
    main()
