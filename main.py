#!/usr/bin/env python3
"""One-line excuse-off entry: write a robot-style excuse for a production
outage to /output/entry.txt.

The excuse text is fixed by the competition prompt, so this script keeps it
as a single constant and focuses on writing it reliably: the output
directory is created, the file is written atomically (via a temporary file
plus rename, so a crash cannot leave a half-written entry), and the result
is verified byte-for-byte before the script exits.
"""

import os
import tempfile

ENTRY = "The deploy failed because the load balancer and I had a disagreement about what 'healthy' means, and it won the argument at 3 a.m."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def ensure_output_dir(path: str) -> str:
    """Create the output directory if missing and return its absolute path."""
    os.makedirs(path, exist_ok=True)
    return os.path.abspath(path)


def write_entry(path: str, text: str) -> None:
    """Write *text* to *path* atomically via a temp file + rename.

    The grader reads the output as a different user, so the final file
    must be world-readable (mode 0644): a temp file is 0600 by default,
    and the mode survives the rename, so chmod it after replacing.
    """
    directory = os.path.dirname(path)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, path)
        os.chmod(path, 0o644)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def verify_entry(path: str, expected: str) -> None:
    """Raise if *path* does not exist or its bytes differ from *expected*."""
    if not os.path.isfile(path):
        raise FileNotFoundError(f"expected output missing: {path}")
    with open(path, "rb") as f:
        actual = f.read()
    if actual != expected.encode("utf-8"):
        raise ValueError(
            f"output mismatch: wrote {len(actual)} bytes, "
            f"expected {len(expected.encode('utf-8'))} bytes"
        )


def main() -> None:
    ensure_output_dir(OUTPUT_DIR)
    write_entry(OUTPUT_PATH, ENTRY)
    verify_entry(OUTPUT_PATH, ENTRY)


if __name__ == "__main__":
    main()
