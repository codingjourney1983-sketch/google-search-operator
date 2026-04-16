#!/usr/bin/env python3
"""Simple command-line password generator."""

from __future__ import annotations

import argparse
import secrets
import string


def generate_password(length: int, use_symbols: bool = True) -> str:
    if length < 4:
        raise ValueError("Password length must be at least 4.")

    letters = string.ascii_letters
    digits = string.digits
    symbols = "!@#$%^&*()-_=+[]{};:,.?/"

    alphabet = letters + digits
    if use_symbols:
        alphabet += symbols

    required_groups = [letters, digits]
    if use_symbols:
        required_groups.append(symbols)

    password_chars = [secrets.choice(group) for group in required_groups]
    password_chars += [secrets.choice(alphabet) for _ in range(length - len(password_chars))]

    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate a secure random password.")
    parser.add_argument(
        "-l",
        "--length",
        type=int,
        default=16,
        help="Password length (minimum: 4).",
    )
    parser.add_argument(
        "--no-symbols",
        action="store_true",
        help="Exclude symbols from the generated password.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    password = generate_password(length=args.length, use_symbols=not args.no_symbols)
    print(password)


if __name__ == "__main__":
    main()
