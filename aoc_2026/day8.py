import math
from functools import cache
from pathlib import Path


@cache
def parent_char(k, seed_len):
    if (ext_k := k - seed_len) < 0:
        return k
    N = int((math.isqrt(8 * ext_k + 1) - 1) // 2)
    return parent_char(N + N * (N + 3) // 2 - ext_k, seed_len)

def part1(data):
    p_seed, p_start, p_len = data

    return ''.join(
        p_seed[parent_char(i, len(p_seed))]
        for i in range(p_start-1, p_start+p_len-1)
    )


def part2(data):
    p_seed, p_start, p_len = data
    p_start += 100000000000000

    return ''.join(
        p_seed[parent_char(i, len(p_seed))]
        for i in range(p_start-1, p_start+p_len-1)
    )


def parse(file):
    return [
        int(value) if value.isdigit() else value
        for line in file.splitlines()
        if (value := line.split(": ")[1])
    ]


if __name__ == "__main__":
    input_file = Path(__file__).parent / "input" / Path(__file__).stem
    DATA = parse(input_file.read_text(encoding="UTF-8"))

    print(f"Phase 1: {part1(DATA)}")
    print(f"Phase 2: {part2(DATA)}")
