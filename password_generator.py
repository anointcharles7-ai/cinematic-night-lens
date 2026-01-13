#!/usr/bin/env python3
"""Generate secure passwords from the command line."""

from __future__ import annotations

import argparse
import secrets
import string
import sys


def build_alphabet(use_lowercase: bool, use_uppercase: bool, use_digits: bool, use_symbols: bool) -> str:
    alphabet = ""
    if use_lowercase:
        alphabet += string.ascii_lowercase
    if use_uppercase:
        alphabet += string.ascii_uppercase
    if use_digits:
        alphabet += string.digits
    if use_symbols:
        alphabet += "!@#$%^&*()-_=+[]{};:,.?/"
    return alphabet


def generate_passwords(length: int, count: int, alphabet: str) -> list[str]:
    if length <= 0:
        raise ValueError("length must be greater than zero")
    if count <= 0:
        raise ValueError("count must be greater than zero")
    return ["".join(secrets.choice(alphabet) for _ in range(length)) for _ in range(count)]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate secure passwords.")
    parser.add_argument("-l", "--length", type=int, default=16, help="length of each password")
    parser.add_argument("-c", "--count", type=int, default=5, help="number of passwords to generate")
    parser.add_argument("--no-lowercase", action="store_true", help="exclude lowercase letters")
    parser.add_argument("--no-uppercase", action="store_true", help="exclude uppercase letters")
    parser.add_argument("--no-digits", action="store_true", help="exclude digits")
    parser.add_argument("--no-symbols", action="store_true", help="exclude symbols")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    alphabet = build_alphabet(
        use_lowercase=not args.no_lowercase,
        use_uppercase=not args.no_uppercase,
        use_digits=not args.no_digits,
        use_symbols=not args.no_symbols,
    )

    if not alphabet:
        print("Error: at least one character set must be enabled.", file=sys.stderr)
        return 1

    try:
        passwords = generate_passwords(args.length, args.count, alphabet)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print("\n".join(passwords))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
