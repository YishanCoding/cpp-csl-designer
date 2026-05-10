#!/usr/bin/env python3
import argparse
import sys
from pathlib import Path


def read_text(args: argparse.Namespace) -> str:
    if args.text is not None:
        return args.text
    if args.file is not None:
        return Path(args.file).read_text(encoding="utf-8").strip()
    return sys.stdin.read().strip()


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate App Store Promotional Text length.")
    parser.add_argument("--text", help="Promotional Text to validate.")
    parser.add_argument("--file", help="File containing Promotional Text.")
    parser.add_argument("--max", type=int, default=170, help="Maximum character count.")
    args = parser.parse_args()

    text = read_text(args)
    count = len(text)
    print(f"{count}/{args.max}")
    if count > args.max:
        print(f"Promotional Text exceeds {args.max} characters.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
