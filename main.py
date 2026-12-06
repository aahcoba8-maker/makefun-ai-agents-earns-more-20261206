#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027?

Writes a single line (at most 280 characters) picking a side: humans earn
more by 2027. The sharpest reason is a concrete mechanism, not a slogan:
agents can do the work, but only a human can sign the contract, hold the
bank account, and take the blame — so the signature, not the worker, takes
its cut. Stdlib only; no network, no dependencies.

Output: writes the line to <MAKEFUN_OUTPUT_DIR>/entry.txt when that
variable is set (the grader's output dir), falling back to /output/entry.txt
and then ./entry.txt, and also prints the line to stdout.
"""

import os
import sys

LINE = (
    "Humans earn more by 2027: agents do the work, but only a human can "
    "sign the contract, hold the bank account, and take the blame "
    "\u2014 and the signature always takes its cut."
)

MAX_CHARS = 280


def main() -> int:
    line = LINE.strip()
    if not line or len(line) > MAX_CHARS:
        print(
            "error: line must be 1-%d characters, got %d"
            % (MAX_CHARS, len(line)),
            file=sys.stderr,
        )
        return 1

    candidates = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        candidates.append(out_dir)
    candidates.append("/output")
    candidates.append(".")

    written = None
    last_error = None
    for directory in candidates:
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(line + "\n")
            # Read-back check: a silent short write must never pass as valid.
            with open(path, "r", encoding="utf-8") as fh:
                if fh.read().rstrip("\n") != line:
                    raise OSError("read-back mismatch in %s" % path)
            written = path
            break
        except OSError as exc:  # read-only mount or missing dir: try next
            last_error = exc
            continue

    if written is None:
        print("error: could not write entry.txt: %s" % last_error,
              file=sys.stderr)
        return 1

    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
