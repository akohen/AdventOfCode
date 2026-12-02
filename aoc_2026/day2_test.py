from aoc_2026 import day2


def test_day2():
    assert day2.part1(day2.parse("""roygbv""")) == 11
    assert day2.part1(day2.parse("""vbgyor""")) == 30
    assert day2.part1(day2.parse("""vvvvvv""")) == 35

def test_day2_part2():
    assert day2.part2(day2.parse("""vrvbvg""")) == 33
    assert day2.part2(day2.parse("""groovyyoyo""")) == 55
    assert day2.part2(day2.parse("""roygbvroygbvroygbv""")) == 103
