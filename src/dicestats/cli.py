"""Command line interface for dicestats."""

import argparse
import json

from .rolls import DiceError, histogram, roll_many, tally


def build_parser():
    """Build the argparse parser for the ``dicestats`` command."""
    parser = argparse.ArgumentParser(
        prog="dicestats",
        description="Roll dice and print the totals as an ASCII histogram.",
    )
    parser.add_argument("dice", help="dice expression such as 3d6")
    parser.add_argument("--rolls", type=int, default=1000, help="number of rolls (default: 1000)")
    parser.add_argument("--seed", type=int, default=None, help="seed for a repeatable run")
    parser.add_argument("--json", action="store_true", help="print tallies as JSON instead")
    return parser


def main(argv=None):
    """Run the command and return a process exit code."""
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.rolls < 1:
        parser.error("--rolls must be a positive integer")
    try:
        count, sides, totals = roll_many(args.dice, args.rolls, args.seed)
    except DiceError as exc:
        parser.error(str(exc))
    counts = tally(totals)
    if args.json:
        payload = {"dice": args.dice, "rolls": args.rolls, "counts": counts}
        print(json.dumps(payload, sort_keys=True))
    else:
        print(f"{count}d{sides} x{args.rolls} seed={args.seed}")
        print(histogram(counts))
    return 0
