"""Advent of Code 2026 - Day 1: https://adventofcode.com/2026/day/1"""
from pathlib import Path
import math

HERE = Path(__file__).parent


def parse(text: str):
    return text.strip().splitlines()


def part1(text: str):
    data = parse(text)
    counter = {}
    for num in data:
        if num not in counter:
            counter[num] = 0
        counter[num] = counter[num] + 1
    counter_list = [[k[0], k[1]] for k in counter.items()]
    s = sorted(counter_list, key=lambda x: x[1], reverse=True) # or get a new sorted list
    ids = [s[0][0], s[1][0], s[2][0]]
    return math.prod(map(int, ids))


def part2(text: str):
    data = parse(text)
    counter = {}
    for num in data:
        if num not in counter:
            counter[num] = 0
        counter[num] = counter[num] + 1
    counter_list = [[k[0], k[1]] for k in counter.items()]
    s = sorted(counter_list, key=lambda x: x[1]) # or get a new sorted list
    ids = [s[0][0], s[1][0], s[2][0]]
    return math.prod(map(int, ids))


if __name__ == "__main__":
    name = "example.txt" if "-e" in __import__("sys").argv else "input.txt"
    text = (HERE / name).read_text()
    print("Part 1:", part1(text))
    print("Part 2:", part2(text))
