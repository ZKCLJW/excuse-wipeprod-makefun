"""Write one excuse one-liner to /output/entry.txt (stdlib only).

Writes to $MAKEFUN_OUTPUT_DIR/entry.txt when set, otherwise to
/output/entry.txt, as the make.fun sandbox expects. Deterministic.
"""

import os

LINE = (
    "The backup's fine — I just need ten minutes and the password "
    "to the backup server, which was... in the database."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
