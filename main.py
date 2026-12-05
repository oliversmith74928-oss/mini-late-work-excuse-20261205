"""One Line Only: The Late-for-Work Excuse Contest — entry.

Writes one original excuse for being late to work to entry.txt.
Pure Python standard library. Deterministic: no clock, no randomness,
no network. Writes only to MAKEFUN_OUTPUT_DIR.
"""
import os

ENTRY = "Sorry I'm late \u2014 the lift broke, so I piggybacked a stranger's dog up nine floors and now we're engaged."


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
