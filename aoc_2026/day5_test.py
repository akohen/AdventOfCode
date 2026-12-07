from aoc_2026 import day5

test_data = day5.parse("""[9] [*9] [/2] [1->9] [oct] [bksp]""")


def test_day5():
    assert day5.part1(test_data) == 4268
    assert day5.part2(test_data) == 35332647
