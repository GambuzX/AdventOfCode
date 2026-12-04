"""Create the folder for a day: python new_day.py 13"""
import sys
from pathlib import Path

ROOT = Path(__file__).parent

SOLUTION = '''"""Advent of Code 2026 - Day {n}: https://adventofcode.com/2026/day/{n}"""
from pathlib import Path

HERE = Path(__file__).parent


def parse(text: str):
    return text.strip().splitlines()


def part1(text: str):
    data = parse(text)
    return None


def part2(text: str):
    data = parse(text)
    return None


if __name__ == "__main__":
    name = "example.txt" if "-e" in __import__("sys").argv else "input.txt"
    text = (HERE / name).read_text()
    print("Part 1:", part1(text))
    print("Part 2:", part2(text))
'''

TEST = '''from pathlib import Path

from day{n:02d} import part1, part2

EXAMPLE = (Path(__file__).parent / "example.txt").read_text()


def test_part1():
    assert part1(EXAMPLE) == None  # TODO: expected answer from the puzzle text


def test_part2():
    assert part2(EXAMPLE) == None  # TODO
'''


def create(n: int) -> None:
    d = ROOT / f"day{n:02d}"
    d.mkdir(exist_ok=True)
    files = {
        f"day{n:02d}.py": SOLUTION.format(n=n),
        f"test_day{n:02d}.py": TEST.format(n=n),
        "example.txt": "",
        "input.txt": "",
    }
    for name, content in files.items():
        p = d / name
        if not p.exists():  # never overwrite your work
            p.write_text(content)
    print(f"ready: {d.name}")


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        create(int(arg))
