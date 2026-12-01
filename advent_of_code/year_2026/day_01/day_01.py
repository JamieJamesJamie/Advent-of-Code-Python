"""Solutions for day 1."""

from collections import Counter
from math import prod

from advent_of_code.helper.solver import Solver


class Day1(Solver):
    """Solver for day 1."""

    @staticmethod
    def parse(puzzle_input: str) -> Counter[int]:
        """Parse input for puzzle 1.

        :param puzzle_input: Input to parse.
        :return: The number of times each ID appears in the input.
        """
        return Counter(int(line) for line in puzzle_input.splitlines())

    @staticmethod
    def part1(parsed_input: Counter[int]) -> int:
        """Solves part 1.

        :param parsed_input: Input to parse.
        :return: The product of the top 3 most common IDs.
        """
        return prod(id for id, _ in parsed_input.most_common(3))

    @staticmethod
    def part2(parsed_input: Counter[int]) -> int:
        """Solves part 2.

        :param parsed_input: The parsed input for the puzzle.
        :return: The product of the bottom 3 least common IDs.
        """
        return prod(id for id, _ in parsed_input.most_common()[-3:])
