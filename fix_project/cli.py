from __future__ import annotations

import argparse
import sys

from .core import collect_fixes, parse_items


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="fix-project",
        description="Filter fix items using a keyword.",
    )
    parser.add_argument(
        "items",
        help="Comma-separated fix items, e.g. 'api bug,ui glitch,docs typo'",
    )
    parser.add_argument(
        "keyword",
        help="Keyword used to filter items.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    parsed = parse_items(args.items)
    filtered = collect_fixes(parsed, args.keyword)
    for item in filtered:
        print(item)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
