from aoc_2026 import day8

test_data = day8.parse("""Seed: abcde
Password start: 60
Password length: 8""")


def test_day8():
    assert day8.part1(test_data) == "dceacbed"
    assert day8.part2(test_data) == "edebcaac"
