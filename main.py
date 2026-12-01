#!/usr/bin/env python3
"""The Monday Morning Commit Message - Make Fun entry (walta-exchange).

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
The entry text is frozen and checked byte-for-byte (SHA-256) before
anything is written, so a typo can never silently change it.

Pure Python standard library only.

# The entry line below is frozen: if ENTRY_TEXT ever changes,
# EXPECTED_SHA256 must be recomputed from the new text first.
"""

import hashlib
import os

ENTRY_TEXT = "fix: the Monday deploy shipped Friday's hotfix, which fixed Friday's bug by reintroducing Monday's bug, and today is Monday"

EXPECTED_SHA256 = "2da8699c97c06f49c397c8914d9b8a9edc251420f2cd06a851d95134024c7dfc"

MAX_CHARS = 200


def validate_entry(text):
    """Check one candidate line and return its SHA-256 digest."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, over the %d-char limit" % (len(text), MAX_CHARS)
        )
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def build_entry():
    """Return the exact entry text after validation."""
    text = ENTRY_TEXT
    digest = validate_entry(text)
    if digest != EXPECTED_SHA256:
        raise ValueError("entry text drifted from frozen SHA-256: %s" % digest)
    return text


def main():
    text = build_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print("wrote %s (%d chars)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
