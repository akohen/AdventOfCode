from pathlib import Path
Q = ord('?')


def instructions(barcode):
    next_patterns, patterns, data = [], [], barcode.encode("ascii")
    for i, char in enumerate(data):
        if char != Q:
            patterns, next_patterns = next_patterns, []
            for pattern in patterns:
                j = i % len(pattern)
                if pattern[j] == Q:
                    pattern[j] = char
                if pattern[j] == char:
                    next_patterns.append(pattern)
        next_patterns.append(bytearray(data[:i+1]))

    return len(next_patterns[0])


def part1(barcodes):
    return sum(instructions(barcode) for barcode in barcodes)


def part2(barcodes):
    return instructions("".join(barcodes))


def parse(file):
    return [line for line in file.split('\n')]


if __name__ == "__main__":
    input_file = Path(__file__).parent / "input" / Path(__file__).stem
    DATA = parse(input_file.read_text(encoding="UTF-8"))

    print(f"Phase 1: {part1(DATA)}")
    print(f"Phase 2: {part2(DATA)}")
