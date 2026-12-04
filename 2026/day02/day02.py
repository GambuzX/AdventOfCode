"""Advent of Code 2026 - Day 2: https://adventofcode.com/2026/day/2"""
from pathlib import Path

HERE = Path(__file__).parent


def parse(text: str):
    return text.strip().splitlines()

positions = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}


def part1(text: str):
    data = parse(text)
    pos = 0
    dist = 0
    for c in data[0]:
        cnum = positions[c]
        offset = (cnum - pos) % 6
        if offset == 0:
            offset = 6
        dist += offset
        pos = cnum
    return dist


def part2(text: str):
    data = parse(text)
    counts = {
        0: 0,
        1: 0,
        2: 0,
        3: 0,
        4: 0,
        5: 0
    }
    for c in data[0]:
        counts[positions[c]] += 1
    
    start_pos = 0
    dist = 0
    while True:
        found = False
        for i in range(6):
            curr_pos = (start_pos - i) % 6
            curr_count = counts[curr_pos]
            if curr_count > 0:
                offset = (curr_pos - start_pos) % 6
                if offset == 0:
                    offset = 6
                dist += offset
                print(curr_pos, offset)
                counts[curr_pos] -= 1
                start_pos = curr_pos
                found = True
                break

        if not found:
            break
    return dist


if __name__ == "__main__":
    name = "example.txt" if "-e" in __import__("sys").argv else "input.txt"
    text = (HERE / name).read_text()
    print("Part 1:", part1(text))
    print("Part 2:", part2(text))
