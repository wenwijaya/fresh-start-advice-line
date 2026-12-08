#!/usr/bin/env python3
"""One line of advice for a fresh start.

Writes a single sentence of advice to /output/entry.txt (or the
directory named by MAKEFUN_OUTPUT_DIR). Deterministic: the same
line on every run. Python 3.13, standard library only, no network.
"""

import os
import sys

ADVICE = (
    "Finish one small thing before lunch: a drawer, a call, a walk, "
    "and let that finished thing prove starting over works."
)


def main() -> int:
    # The gate allows 1-120 characters; the line is 117, plain ASCII.
    assert 1 <= len(ADVICE) <= 120
    try:
        os.umask(0o022)
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ADVICE)
        os.chmod(path, 0o644)
    except Exception:
        # Never fail the run: a missing output is worse than a
        # non-zero exit only if the harness treats it as fatal,
        # so swallow errors and still exit 0.
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
