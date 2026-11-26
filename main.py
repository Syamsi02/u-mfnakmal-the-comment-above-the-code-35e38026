#!/usr/bin/env python3
"""The Comment Above the Code.

Writes one funny, painfully honest comment — the kind a developer leaves
above fragile production code — to /output/entry.txt (1-200 characters).
Pure standard library, fully deterministic: the same line every run.
"""

import os

COMMENT = "// The sleep(3) below is load-bearing. Remove it and payroll stops working on Fridays."


def main() -> None:
    # The gate allows 1-200 characters; fail loudly instead of shipping
    # a line the judge will never see.
    if not 1 <= len(COMMENT) <= 200:
        raise SystemExit("comment must be 1-200 characters, got %d" % len(COMMENT))
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(COMMENT)
    print(COMMENT)


if __name__ == "__main__":
    main()
