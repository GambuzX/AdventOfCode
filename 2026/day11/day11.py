"""Advent of Code 2026 - Day 11: https://adventofcode.com/2026/day/11"""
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
