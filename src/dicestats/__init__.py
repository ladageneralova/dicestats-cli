"""Seeded dice rolling with an ASCII histogram."""

from .rolls import DiceError, histogram, parse_dice, roll_many, tally

__all__ = ["DiceError", "histogram", "parse_dice", "roll_many", "tally"]
__version__ = "0.1.0"
