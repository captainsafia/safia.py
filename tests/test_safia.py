"""Tests for the safia package."""

from __future__ import annotations

import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import safia
from safia.core import _DAD_JOKES, _PROVERBS


class SafiaTests(unittest.TestCase):
    def test_joke_returns_string(self) -> None:
        value = safia.joke()
        self.assertIsInstance(value, str)

    def test_joke_returns_known_joke(self) -> None:
        self.assertIn(safia.joke(), _DAD_JOKES)

    def test_wisdom_returns_string(self) -> None:
        value = safia.wisdom()
        self.assertIsInstance(value, str)

    def test_wisdom_returns_known_proverb(self) -> None:
        self.assertIn(safia.wisdom(), _PROVERBS)


if __name__ == "__main__":
    unittest.main()
