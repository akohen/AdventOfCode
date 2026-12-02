from pathlib import Path


def part1(instructions):
    current = 0
    for step in instructions:
        current += (step - current) % 6 or 6
    return current


def part2(instructions):
    return part1(sorted(instructions, key=lambda x: (x != 0, -x)))


def parse(file):
    return ['roygbv'.find(c) for c in file]


if __name__ == "__main__":
    input_file = Path(__file__).parent / "input" / Path(__file__).stem
    DATA = parse(input_file.read_text(encoding="UTF-8"))

    print(f"Phase 1: {part1(DATA)}")
    print(f"Phase 2: {part2(DATA)}")
