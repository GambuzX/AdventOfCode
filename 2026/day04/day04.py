"""Advent of Code 2026 - Day 4: https://adventofcode.com/2026/day/4"""
from pathlib import Path
import itertools

HERE = Path(__file__).parent


def parse(text: str):
    return text.strip().splitlines()

# roygbv

def match(text: str, pattern: str):
    y = len(pattern)
    extended = (text * (y // len(text) + 1))[:y]
    for i in range(len(pattern)):
        if pattern[i] == '?':
            continue
        if extended[i] != pattern[i]:
            return False
    return True


def part1(text: str):
    data = parse(text)
    res = 0
    for line in data:
        line_len = len(line)

        # prepare alphabet
        alphabet = set()
        for c in line:
            alphabet.add(c)
        if '?' in alphabet:
            alphabet.remove('?')

        if len(alphabet) == 0:
            res += 1
            continue

        all_perms = []
        for length in range(max(1, len(alphabet)), line_len+1):
            perms = ["".join(p) for p in itertools.product(sorted(alphabet), repeat=length)]
            all_perms.extend(perms)

        for test in all_perms:
            if match(test, line):
                res += len(test)
                #print(line, len(test))
                break
    return res


def part2_slow(text: str):
    data = parse(text)
    line = "".join(data)

    letters = ['r', 'o', 'y', 'g', 'b', 'v']
    options = [str(line[0])]

    for c in line[1:]:
        extension = [c] if c != '?' else letters
        new_options  = []
        for option in options:
            for c2 in extension:
                new_options.append(option + c2)
        options = new_options

        for option in options:
            if match(option, line):
                return len(option)

    return 0

def chunk_string(s: str, x: int) -> list[str]:
    # Slice every 'x' characters and pad the right side with '?' up to length 'x'
    return [s[i:i + x].ljust(x, "?") for i in range(0, len(s), x)]

def part2(text: str):
    data = parse(text)
    line = "".join(data)

    for length in range(1, len(line)):
        chunked = chunk_string(line, length)
        conflict = False
        for i in range(length):
            seen = set()
            for chunk in chunked:
                char = chunk[i]
                if char != '?':
                    seen.add(char)
            if len(seen) > 1:
                conflict = True
                break
        if not conflict:
            return length

    return 0


if __name__ == "__main__":
    name = "example.txt" if "-e" in __import__("sys").argv else "input.txt"
    text = (HERE / name).read_text()
    #print("Part 1:", part1(text))
    print("Part 2:", part2(text))
