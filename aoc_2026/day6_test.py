from aoc_2026 import day6

test_data = day6.parse("""7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3""")


def test_day6():
    assert day6.part1(test_data) == 6
    assert day6.part2(test_data) == '12,22'
