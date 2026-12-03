from itertools import combinations, groupby
from pathlib import Path


def part1(points):
    total = 0

    for _, group in groupby(points, key=lambda p: p[1]):
        for base, top in combinations(list(group), 2):
            step = base[1] + top[0] - base[0]
            if (base[0], step) in points and (top[0], step) in points:
                total += 1

    return total


def part2(data):
    points, seen = set(data), set()

    for a, b in combinations(points, 2):
        step_x = b[0] - a[0]
        step_y = b[1] - a[1]
        c = (a[0]-step_y, a[1]+step_x)
        d = (c[0]+step_x, c[1]+step_y)
        if c in points and d in points:
            seen.add(tuple(sorted((a, b, c, d))))

    return len(seen)


def parse(file):
    return [(x, y) for y, line in enumerate(file.split('\n')) for x, col in enumerate(line) if col == '#']


if __name__ == "__main__":
    input_file = Path(__file__).parent / "input" / Path(__file__).stem
    DATA = parse(input_file.read_text(encoding="UTF-8"))

    print(f"Phase 1: {part1(DATA)}")
    print(f"Phase 2: {part2(DATA)}")
