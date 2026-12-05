"""Advent of Code 2026 - Day 5: https://adventofcode.com/2026/day/5"""
from pathlib import Path
from itertools import permutations, product
from collections import deque

HERE = Path(__file__).parent


def parse(text: str):
    return text.strip().splitlines()

def process_simple(val, btn):
    if val == 0:
        return int(btn)
    return int(str(val) + btn)


def process_mult(val, btn):
    if val == 0:
        return 0
    return val * int(btn[1:])


def process_div(val, btn):
    if val == 0:
        return 0
    return int(val / int(btn[1:]))


def process_arrow(val, btn):
    sval = str(val)
    change = btn.split("->")

    newv = ""
    for c in sval:
        if c == change[0]:
            newv += change[1]
        else:
            newv += c
    return int(newv)


def process_octal(val, btn):
    octal = f"{val:o}"
    return int(octal)


def process_bksp(val, btn):
    if val == 0 or val < 10:
        return val
    
    sval = str(val)
    return int(sval[:-1])


def process_buttons(btns):
    val = 0
    for btn in btns:
        c0 = btn[0]
        has_arrow = "->" in btn
        is_oct = btn == "oct"
        is_bksp = btn == "bksp"

        res = 0
        if is_oct:
            res = process_octal(val, btn)
        elif is_bksp:
            res = process_bksp(val, btn)
        elif has_arrow:
            res = process_arrow(val, btn)
        elif c0 == '/':
            res = process_div(val, btn)
        elif c0 == '*':
            res = process_mult(val, btn)
        else:
            res = process_simple(val, btn)
        val = res

    return val


def part1(text: str):
    data = parse(text)
    options = data[0].split(" ")
    options = [option[1:-1] for option in options]

    counter = 0
    perms = []
    for r in range(1,4):
        perms.extend(product(options, repeat=r))

    nums = set()
    for perm in perms:
        res = process_buttons(perm)
        #print(perm, res)
        nums.add(res)

    for num in nums:
        counter += num

    return counter


def part2(text: str):
    data = parse(text)
    options = data[0].split(" ")
    options = [option[1:-1] for option in options]

    found = set()
    q = deque()
    q.append(0)

    while len(q):
        val = q[0]
        q.popleft()

        for btn in options:
            c0 = btn[0]
            has_arrow = "->" in btn
            is_oct = btn == "oct"
            is_bksp = btn == "bksp"

            res = 0
            if is_oct:
                res = process_octal(val, btn)
            elif is_bksp:
                res = process_bksp(val, btn)
            elif has_arrow:
                res = process_arrow(val, btn)
            elif c0 == '/':
                res = process_div(val, btn)
            elif c0 == '*':
                res = process_mult(val, btn)
            else:
                res = process_simple(val, btn)

            if len(str(res)) > 4:
                continue

            if res not in found:
                found.add(res)
                q.append(res)


    total = 0
    for f in found:
        total += f
    return total


if __name__ == "__main__":
    name = "example.txt" if "-e" in __import__("sys").argv else "input.txt"
    text = (HERE / name).read_text()
    print("Part 1:", part1(text))
    print("Part 2:", part2(text))
