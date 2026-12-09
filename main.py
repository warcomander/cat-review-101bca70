"""Write the cat's one-line review of a standing desk to entry.txt.

The program holds the review in a single constant, writes it byte-for-byte
to entry.txt inside the chosen output directory, and prints the same line
to standard output so the result is visible in one run. The output file
contains exactly the review line and nothing else, so it can be judged as
a single sentence on its own.
"""

import argparse
import os
import sys

LINE = "One star: he bought a standing desk to fix his back, and now he stands all day, further from my lap than ever."


def resolve_out_dir(cli_dir):
    """Pick the output directory: CLI flag first, then env var, then /output."""
    if cli_dir:
        return cli_dir
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the cat's one-line review to entry.txt."
    )
    parser.add_argument(
        "--out-dir",
        default=None,
        help="Directory to write entry.txt into (default: $MAKEFUN_OUTPUT_DIR or /output).",
    )
    args = parser.parse_args(argv)

    out_dir = resolve_out_dir(args.out_dir)
    os.makedirs(out_dir, exist_ok=True)

    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)

    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
