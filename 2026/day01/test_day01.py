from pathlib import Path

from day01 import part1, part2

EXAMPLE = (Path(__file__).parent / "example.txt").read_text()


def test_part1():
    assert part1(EXAMPLE) == None  # TODO: expected answer from the puzzle text


def test_part2():
    assert part2(EXAMPLE) == None  # TODO
