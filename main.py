#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered — make.fun entry.

The contest asks for a single line, at most 140 characters, about the
pettiest thing a piece of software has ever done to a person. The
sealed scorer accepts UTF-8 text of 1 to 140 characters; the asserts
below enforce that (and the one-line rule) before any file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 118 characters — the password manager that fills your
# password in, then demands you type it back to prove you're human.
# The pettiness is in the detail: it does not forget your password,
# it makes you re-perform the one job you hired it to do.
ENTRY = "My password manager autofilled my password, then asked me to prove I'm human by typing the password it just filled in."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    write_entry()
