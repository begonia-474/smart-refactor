"""CLI entry point for smart-refactor."""

import argparse
import sys


def main():
    parser = argparse.ArgumentParser(
        prog="smart-refactor",
        description="AI-powered code refactoring agent",
    )
    subparsers = parser.add_subparsers(dest="command")

    # scan command
    scan_parser = subparsers.add_parser("scan", help="Scan and analyze code smells")
    scan_parser.add_argument("--dir", default=".", help="Target directory")
    scan_parser.add_argument("--force", action="store_true", help="Ignore cache")
    scan_parser.add_argument("--verbose", action="store_true", help="Verbose output")

    # refactor command
    refactor_parser = subparsers.add_parser("refactor", help="Execute refactoring")
    refactor_parser.add_argument("--dir", default=".", help="Target directory")
    refactor_parser.add_argument("--dry-run", action="store_true", help="Preview only")
    refactor_parser.add_argument("--apply", action="store_true", help="Apply changes")

    # report command
    report_parser = subparsers.add_parser("report", help="Generate report")
    report_parser.add_argument("-o", "--output", help="Output file path")
    report_parser.add_argument("--date", help="Report date (YYYY-MM-DD)")

    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        sys.exit(0)

    print(f"[smart-refactor] Command '{args.command}' not yet implemented.")


if __name__ == "__main__":
    main()
