from __future__ import annotations

import argparse


def build_output(user_input: str) -> str:
    cleaned_input = user_input.strip()
    return f"Output: {cleaned_input}"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Read one input value and print one output value."
    )
    parser.add_argument(
        "user_input",
        nargs="?",
        help="Single input value to process.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    user_input = args.user_input if args.user_input is not None else input("Enter input: ")
    print(build_output(user_input))


if __name__ == "__main__":
    main()
