from aoc_2026 import day3

test_data1 = day3.parse("""#.#.#
.....
#.#.#
.....
#.#.#""")

test_data2 = day3.parse("""#####
#####
#####
#####
#####""")

test_data3 = day3.parse(""".#...
....#
.....
#....
...#.""")


def test_day3():
    assert day3.part1(test_data1) == 5
    assert day3.part1(test_data2) == 30
    assert day3.part2(test_data3) == 1
