"""The Database Is Its Backup — one-line entry for make.fun.

Writes the single excuse line to entry.txt in the output directory
named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

ENTRY = "I let ops patch orders in a shared CSV 'just for launch week'; a year on, billing, refunds, and the warehouse read it as truth, so the database is merely its backup."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
