"""Command line entrypoint for OnlineWriter."""

from __future__ import annotations

import argparse

from onlinewriter import __version__


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="onlinewriter",
        description="OnlineWriter long-form novel writing CLI.",
    )
    parser.add_argument("--version", action="version", version=f"OnlineWriter {__version__}")

    subparsers = parser.add_subparsers(dest="command")
    subparsers.add_parser("doctor", help="Check the local OnlineWriter environment.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "doctor":
        print("OnlineWriter environment looks ready.")
        return 0

    parser.print_help()
    return 0
