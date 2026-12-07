from functools import cache
from pathlib import Path


@cache
def compute(state, button):
    if button[0] == '+':
        return state * 10 + button[1]
    if button[0] == '*':
        return state * button[1]
    if button[0] == '/':
        return state // button[1]
    if button[0] == 'oct':
        return int(oct(state)[2:])
    if button[0] == 'bksp':
        return state//10
    return int(str(state).replace(button[1], button[2]))


def part1(buttons):
    seen, depth = {0}, {0}
    for _ in range(3):
        next_depth = set()
        for state in depth:
            for button in buttons:
                state_new = compute(state, button)
                if state_new not in seen:
                    seen.add(state_new)
                    next_depth.add(state_new)
        depth = next_depth

    return sum(seen)


def part2(buttons):
    seen, depth = {0}, {0}
    for _ in range(25):
        next_depth = set()
        for state in depth:
            for button in buttons:
                state_new = compute(state, button)
                if len(str(state_new)) < 5 and state_new not in seen:
                    seen.add(state_new)
                    next_depth.add(state_new)
        depth = next_depth

    return sum(seen)


def parse(file):
    def get_instruction(cmd):
        if cmd in ['oct', 'bksp']:
            return (cmd,)
        if cmd[0] in ['*', '/']:
            return (cmd[0], int(cmd[1:]))
        if '->' in cmd:
            return ('->', cmd[0], cmd[-1])
        return ('+', int(cmd))
    return [get_instruction(cmd[1:-1]) for cmd in file.split(' ')]


if __name__ == "__main__":
    input_file = Path(__file__).parent / "input" / Path(__file__).stem
    DATA = parse(input_file.read_text(encoding="UTF-8"))

    print(f"Phase 1: {part1(DATA)}")
    print(f"Phase 2: {part2(DATA)}")
