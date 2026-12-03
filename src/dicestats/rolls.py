"""Dice expression parsing and seeded rolling helpers."""

import random
import re

DICE_PATTERN = re.compile(r"^(\d{1,3})d(\d{1,4})$")


class DiceError(ValueError):
    """Raised when a dice expression cannot be parsed."""


def parse_dice(expression):
    """Return ``(count, sides)`` for an expression like ``3d6``."""
    match = DICE_PATTERN.match(expression.strip().lower())
    if not match:
        raise DiceError(f"invalid dice expression: {expression!r}")
    count, sides = int(match.group(1)), int(match.group(2))
    if count < 1 or sides < 2:
        raise DiceError("dice count must be at least 1 and sides at least 2")
    return count, sides


def roll_once(count, sides, rng):
    """Roll ``count`` dice with ``sides`` faces and return the total."""
    return sum(rng.randint(1, sides) for _ in range(count))


def roll_many(expression, rolls, seed=None):
    """Roll the expression ``rolls`` times and return count, sides, totals."""
    count, sides = parse_dice(expression)
    rng = random.Random(seed)
    totals = [roll_once(count, sides, rng) for _ in range(rolls)]
    return count, sides, totals
