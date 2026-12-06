"""Tests for the dicestats package."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from dicestats.rolls import DiceError, histogram, parse_dice, roll_many, tally


class ParseDiceTest(unittest.TestCase):
    def test_reads_count_and_sides(self):
        self.assertEqual(parse_dice("3d6"), (3, 6))

    def test_ignores_case_and_padding(self):
        self.assertEqual(parse_dice(" 2D8 "), (2, 8))

    def test_rejects_missing_parts(self):
        for expression in ("d6", "3x6", "", "3d"):
            with self.subTest(expression=expression):
                with self.assertRaises(DiceError):
                    parse_dice(expression)

    def test_rejects_out_of_range_values(self):
        for expression in ("0d6", "3d1"):
            with self.subTest(expression=expression):
                with self.assertRaises(DiceError):
                    parse_dice(expression)


class RollManyTest(unittest.TestCase):
    def test_returns_requested_number_of_totals(self):
        _, _, totals = roll_many("3d6", 50, seed=7)
        self.assertEqual(len(totals), 50)

    def test_totals_stay_within_bounds(self):
        _, _, totals = roll_many("2d10", 200, seed=11)
        self.assertTrue(all(2 <= value <= 20 for value in totals))

    def test_seed_makes_runs_repeatable(self):
        first = roll_many("3d6", 30, seed=7)[2]
        second = roll_many("3d6", 30, seed=7)[2]
        self.assertEqual(first, second)

    def test_different_seeds_diverge(self):
        first = roll_many("3d6", 30, seed=7)[2]
        second = roll_many("3d6", 30, seed=8)[2]
        self.assertNotEqual(first, second)


class TallyTest(unittest.TestCase):
    def test_counts_add_up(self):
        counts = tally([3, 4, 4, 5])
        self.assertEqual(sum(counts.values()), 4)
        self.assertEqual(counts[4], 2)

    def test_keys_are_sorted(self):
        self.assertEqual(list(tally([5, 3, 4]).keys()), [3, 4, 5])


class HistogramTest(unittest.TestCase):
    def test_empty_input_returns_empty_string(self):
        self.assertEqual(histogram({}), "")

    def test_prints_every_value_in_range(self):
        lines = histogram({3: 1, 4: 0, 5: 2}).splitlines()
        self.assertEqual(len(lines), 3)
        self.assertTrue(lines[0].startswith("  3 |"))

    def test_peak_value_gets_longest_bar(self):
        lines = histogram({3: 1, 4: 4}).splitlines()
        self.assertGreater(lines[1].count("#"), lines[0].count("#"))


if __name__ == "__main__":
    unittest.main()
