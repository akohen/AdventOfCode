from aoc_2026 import day1

test_data = day1.parse("""57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76""")


def test_day1():
    assert day1.part1(test_data) == 186276
    assert day1.part2(test_data) == 193050
