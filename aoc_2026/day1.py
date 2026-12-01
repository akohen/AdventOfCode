from collections import Counter
from math import prod
from pathlib import Path


def part1(containers):
    return prod(next(zip(*Counter(containers).most_common(3))))


def part2(containers):
    return prod(next(zip(*Counter(containers).most_common()[:-4:-1])))


def parse(file):
    return [int(line) for line in file.split('\n')]


if __name__ == "__main__":
    input_file = Path(__file__).parent / "input" / Path(__file__).stem
    DATA = parse(input_file.read_text(encoding="UTF-8"))

    print(f"Phase 1: {part1(DATA)}")
    print(f"Phase 2: {part2(DATA)}")
