"""Write the competition entry: one funny, painfully honest comment line.

The line is written to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only, deterministic.
"""

import os

ENTRY_TEXT = (
    "// This function is held together by a bug "
    "that three other bugs depend on. Do not fix it."
)

assert 1 <= len(ENTRY_TEXT) <= 200, "entry must be 1-200 characters"
assert ENTRY_TEXT.strip(), "entry must not be only whitespace"
assert "\n" not in ENTRY_TEXT and "\r" not in ENTRY_TEXT, "entry must be a single line"


def write_entry(out_dir: str) -> str:
    """Write ENTRY_TEXT to <out_dir>/entry.txt atomically; return the path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)
    # Verify what landed on disk, byte for byte.
    with open(path, encoding="utf-8", newline="") as f:
        assert f.read() == ENTRY_TEXT, "written entry does not match ENTRY_TEXT"
    return path


def main() -> None:
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
