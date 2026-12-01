"""Tests for Day1 Solution class."""

from collections import Counter

import pytest

from advent_of_code.year_2026.day_01.day_01 import Day1
from tests.year_2026.abstract_test_day_2026 import AbstractTestDay2026


@pytest.mark.parametrize("example", [1], indirect=True)
class TestDay(AbstractTestDay2026):
    """Test class for testing day 1."""

    @staticmethod
    def day() -> int:
        """Returns the day that is being tested.

        :return: The day that is being tested.
        """
        return 1

    @staticmethod
    def solver() -> type[Day1]:
        """Returns the Solver class that is being tested.

        :return: The solver class that is being tested.
        """
        return Day1

    def test_parse_example(self, example):
        """Test that example input is parsed correctly.

        :param example: Parsed input from example file.
        """
        assert example == Counter({43: 5, 45: 2, 55: 1, 57: 6, 76: 4, 78: 3})

    def test_part1_example(self, example):
        """Test part 1 on example input.

        :param example: Parsed input from example file.
        """
        assert self.solver().part1(example) == 186276

    def test_part2_example(self, example):
        """Test part 2 on example input.

        :param example: Parsed input from example file.
        """
        assert self.solver().part2(example) == 193050
