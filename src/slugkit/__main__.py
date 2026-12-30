"""Command line: python -m slugkit TEXT [--max-length N]."""

from __future__ import annotations

import argparse
import sys

from slugkit.core import slugify


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m slugkit", description="Turn text into a URL slug."
    )
    parser.add_argument("text", help="the text to turn into a slug")
    parser.add_argument(
        "--max-length",
        type=int,
        default=None,
        help="longest slug to print (at least 1)",
    )
    args = parser.parse_args(argv)
    try:
        slug = slugify(args.text, args.max_length)
    except ValueError as error:
        parser.error(str(error))
    print(slug)
    return 0


if __name__ == "__main__":
    sys.exit(main())
