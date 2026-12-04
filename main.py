#!/usr/bin/env python3
"""wrong-fix-apology: writes the chosen one-line apology to /output/entry.txt."""

import hashlib
import os

ENTRY = "Sorry \u2014 I confidently fixed the wrong bug, deployed it with a smile, and only noticed when the real bug sent a thank-you note."

# Expected SHA-256 of ENTRY encoded as UTF-8 with no trailing newline.
# Any change to the entry text (even one byte) fails the self-check below.
EXPECTED_SHA256 = "1318f40fecadedfdf1c99aa95189e2ab5f1bb47a7c44b958072edb5e249b63aa"

MIN_CHARS = 1
MAX_CHARS = 200


def main() -> None:
    # Gate: length in characters (the bounty counts characters, not bytes).
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        raise SystemExit(
            f"entry length {len(ENTRY)} chars is outside the gate "
            f"{MIN_CHARS}\u2013{MAX_CHARS}"
        )
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    # Single-line entry: reject any newline so the output can never gain
    # a trailing newline or line break.
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line with no newline characters")

    # Pre-write check: the constant itself must hash to the expected value,
    # catching an accidental edit of the entry text before anything is written.
    expected_bytes = ENTRY.encode("utf-8")
    if hashlib.sha256(expected_bytes).hexdigest() != EXPECTED_SHA256:
        raise SystemExit(
            "entry text does not match EXPECTED_SHA256; refusing to write"
        )

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Verify after write: read back, compare exact bytes, then re-hash.
    with open(path, "rb") as f:
        written = f.read()
    if written != expected_bytes:
        raise SystemExit("verification failed: /output/entry.txt does not match the entry text")
    actual_hash = hashlib.sha256(written).hexdigest()
    if actual_hash != EXPECTED_SHA256:
        raise SystemExit(
            f"verification failed: sha256 {actual_hash} != expected {EXPECTED_SHA256}"
        )
    print(f"wrote {len(ENTRY)} chars to {path} (sha256 {actual_hash})")


if __name__ == "__main__":
    main()
