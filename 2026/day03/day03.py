"""Advent of Code 2026 - Day 3: https://adventofcode.com/2026/day/3"""
from pathlib import Path
import math

HERE = Path(__file__).parent


def parse(text: str):
    return text.strip().splitlines()


def part1(text: str):
    data = parse(text)
    counter = 0
    height = len(data)
    length = len(data[0])

    for i in range(length-1):
        for j in range(height-1):
            s1 = data[j][i]
            if s1 != '#':
                continue

            h_space = height - j - 1
            l_space = length - i - 1
            min_space = min(h_space, l_space)
            for l in range(1, min_space+1):
                s2 = data[j][i+l]
                s3 = data[j+l][i]
                s4 = data[j+l][i+l]
                if s2 == '#' and s3 == '#' and s4 == '#':
                    counter += 1
    return counter


def part2(text: str):
    data = parse(text)
    
    '''
    sum part 1 + new ones

    news ones:
    go through all cells and capture those with a '#'
    sort those cells for top first, left first
    go from top left, right to down
        for each, go through all cells that are on the right of it
        capture the w and l offsets
        try to find squares using +l and -w etc
        if found, count
        need to check if this avoids duplicates
    '''

    counter = part1(text)
    height = len(data)
    length = len(data[0])
    saved_locations = []

    for j in range(height):
        for i in range(length):
            s1 = data[j][i]
            if s1 != '#':
                continue
            saved_locations.append([i,j])
    print(saved_locations)
    for iter in range(len(saved_locations)):
        pos1 = saved_locations[iter]
        for iter2 in range(iter+1, len(saved_locations)):
            pos2 = saved_locations[iter2]

            size_x = pos2[0] - pos1[0]
            size_y = pos2[1] - pos1[1]

            if size_y <= 0 or size_x <= 0:
                continue

            pos3 = [pos1[0]-size_y, pos1[1] + size_x]
            pos4 = [pos3[0]+size_x, pos3[1] + size_y]

            if pos3[1] < 0 or pos3[1] >= height:
                continue
            
            if pos3[0] < 0 or pos3[0] >= length:
                continue

            if pos4[1] < 0 or pos4[1] >= height:
                continue
            
            if pos4[0] < 0 or pos4[0] >= length:
                continue

            if data[pos3[1]][pos3[0]] == '#' and data[pos4[1]][pos4[0]] == '#':
                counter += 1

    return counter


if __name__ == "__main__":
    name = "example.txt" if "-e" in __import__("sys").argv else "input.txt"
    text = (HERE / name).read_text()
    print("Part 1:", part1(text))
    print("Part 2:", part2(text))
