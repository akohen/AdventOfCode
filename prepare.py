"""Advent of Code helper.

    prepare.py [new] [YEAR DAY]    create day/test templates + download input (default: today)
    prepare.py YEAR DAY            shortcut for `new YEAR DAY`
    prepare.py input YEAR [DAY]    download input for one day, or all unlocked days of a year
    prepare.py input --all         download all unlocked days of every aoc_YYYY folder

Authentication: set AOC_COOKIE (the `session` cookie value) or put it in a `.aoc_cookie` file next to this script.
"""

import argparse
import os
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib import request
from urllib.error import HTTPError, URLError

ROOT = Path(__file__).parent
USER_AGENT = "python-urllib (personal Advent of Code helper script)"
EST = timezone(timedelta(hours=-5))  # puzzles unlock at midnight EST
MIN_YEAR, MAX_YEAR = 2015, 2099  # first AoC edition, arbitrary upper bound
DELAY_BETWEEN_DOWNLOADS = 0.3  # seconds, be polite in bulk mode

CODE_TEMPLATE = """from pathlib import Path

def part1(data):
    return data


def part2(data):
    return len(data)


def parse(file):
    return [line for line in file.split('\\n')]


if __name__ == "__main__":
    input_file = Path(__file__).parent / "input" / Path(__file__).stem
    DATA = parse(input_file.read_text(encoding="UTF-8"))

    print(f"Phase 1: {part1(DATA)}")
    print(f"Phase 2: {part2(DATA)}")
"""

TEST_TEMPLATE = """from aoc_{year} import day{day}

test_data = day{day}.parse(\""" \""")


def test_day{day}():
    assert day{day}.part1(test_data) == 1
    #assert day{day}.part2(test_data) == 1
"""


class AocError(Exception):
    pass


# --- paths & calendar --------------------------------------------------------

def year_dir(year: int) -> Path:
    return ROOT / f"aoc_{year}"


def code_path(year: int, day: int) -> Path:
    return year_dir(year) / f"day{day}.py"


def test_path(year: int, day: int) -> Path:
    return year_dir(year) / f"day{day}_test.py"


def input_path(year: int, day: int) -> Path:
    return year_dir(year) / "input" / f"day{day}"


def check_year(year: int) -> None:
    if not MIN_YEAR <= year <= MAX_YEAR:
        raise AocError(f"Invalid year {year} ({MIN_YEAR}-{MAX_YEAR})")


def days_in_year(year: int) -> int:
    return 25 if year < 2025 else 12


def is_unlocked(year: int, day: int) -> bool:
    release = datetime(year, 12, day, tzinfo=EST)
    return datetime.now(timezone.utc) >= release


def unlocked_days(year: int) -> list[int]:
    return [d for d in range(1, days_in_year(year) + 1) if is_unlocked(year, d)]


def existing_years() -> list[int]:
    return sorted(int(p.name[4:]) for p in ROOT.glob("aoc_[0-9][0-9][0-9][0-9]") if p.is_dir())


# --- input download ------------------------------------------------------------

def get_cookie() -> str:
    cookie = os.environ.get("AOC_COOKIE")
    cookie_file = ROOT / ".aoc_cookie"
    if not cookie and cookie_file.is_file():
        cookie = cookie_file.read_text(encoding="utf-8")
    cookie = (cookie or "").strip()
    if not cookie:
        raise AocError("No session cookie: set AOC_COOKIE or create a .aoc_cookie file")
    return cookie


def fetch_input(year: int, day: int, cookie: str) -> str:
    req = request.Request(
        url=f"https://adventofcode.com/{year}/day/{day}/input",
        headers={"Cookie": f"session={cookie}", "User-Agent": USER_AGENT},
    )
    try:
        with request.urlopen(req, timeout=30) as response:
            return response.read().decode("utf-8")
    except HTTPError as e:
        if e.code in (400, 401, 500):
            raise AocError("Authentication failed: the session cookie is invalid or expired") from e
        if e.code == 404:
            raise AocError("Input not available (puzzle not unlocked?)") from e
        raise AocError(f"HTTP {e.code}") from e
    except URLError as e:
        raise AocError(f"Network error: {e.reason}") from e


def download_input(year: int, day: int, cookie: str, force: bool = False) -> str:
    """Returns 'downloaded' or 'skipped'; raises AocError on failure."""
    target = input_path(year, day)
    if target.is_file() and not force:
        return "skipped"
    if not is_unlocked(year, day):
        raise AocError("not unlocked yet")
    content = fetch_input(year, day, cookie).strip()
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_name(target.name + ".tmp")
    tmp.write_text(content, encoding="utf-8")
    tmp.replace(target)  # atomic: never leave a partial file behind
    return "downloaded"


def cmd_input(args) -> int:
    if args.all:
        targets = [(y, d) for y in existing_years() for d in unlocked_days(y)]
    elif args.year is None:
        raise AocError("Give a YEAR (and optionally a DAY), or use --all")
    else:
        check_year(args.year)
        if args.day is None:
            targets = [(args.year, d) for d in unlocked_days(args.year)]
        elif 1 <= args.day <= days_in_year(args.year):
            targets = [(args.year, args.day)]
        else:
            raise AocError(f"Invalid day {args.day} for {args.year} (1-{days_in_year(args.year)})")

    if args.dry_run:
        for year, day in targets:
            status = "exists" if input_path(year, day).is_file() and not args.force else "would download"
            print(f"{year} day {day}: {status}")
        return 0

    cookie = get_cookie()
    counts = {"downloaded": 0, "skipped": 0, "failed": 0}
    for year, day in targets:
        try:
            status = download_input(year, day, cookie, args.force)
        except AocError as e:
            if "Authentication" in str(e):
                raise  # no point continuing
            counts["failed"] += 1
            print(f"{year} day {day}: FAILED - {e}")
            continue
        counts[status] += 1
        if status == "downloaded":
            print(f"{year} day {day}: downloaded")
            time.sleep(DELAY_BETWEEN_DOWNLOADS)
    print(f"Done: {counts['downloaded']} downloaded, {counts['skipped']} already present, {counts['failed']} failed")
    return 1 if counts["failed"] else 0


# --- templates ------------------------------------------------------------------

def cmd_new(args) -> int:
    today = datetime.now(EST)
    year = args.year if args.year is not None else today.year
    day = args.day if args.day is not None else today.day
    check_year(year)
    if not 1 <= day <= days_in_year(year):
        raise AocError(f"Invalid day {day} for {year} (1-{days_in_year(year)})")
    for path in (code_path(year, day), test_path(year, day)):
        if path.is_file():
            raise AocError(f"File {path} already exists (use `input {year} {day}` to only download the input)")

    if not year_dir(year).is_dir():
        year_dir(year).mkdir(parents=True)
        print(f"Created {year_dir(year)}")
    init_file = year_dir(year) / "__init__.py"
    if not init_file.exists():  # needed so tests can `from aoc_YYYY import dayN`
        init_file.touch()
        print(f"Created {init_file}")

    code_path(year, day).write_text(CODE_TEMPLATE, encoding="utf-8")
    test_path(year, day).write_text(TEST_TEMPLATE.format(year=year, day=day), encoding="utf-8")
    print(f"Created {code_path(year, day)}\nCreated {test_path(year, day)}")

    try:
        print(f"Input: {download_input(year, day, get_cookie(), force=args.force)}")
    except AocError as e:
        print(f"Input not downloaded: {e}", file=sys.stderr)

    print(f"https://adventofcode.com/{year}/day/{day}")
    print(f"https://adventofcode.com/{year}/day/{day}/input")
    return 0


# --- CLI ----------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Advent of Code helper", epilog=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command")

    new = sub.add_parser("new", help="create day + test files and download the input")
    new.add_argument("year", type=int, nargs="?")
    new.add_argument("day", type=int, nargs="?")
    new.add_argument("--force", action="store_true", help="re-download the input if it exists")
    new.set_defaults(func=cmd_new)

    inp = sub.add_parser("input", help="download input without creating any file")
    inp.add_argument("year", type=int, nargs="?")
    inp.add_argument("day", type=int, nargs="?")
    inp.add_argument("--all", action="store_true", help="every year that has an aoc_YYYY folder")
    inp.add_argument("--force", action="store_true", help="overwrite existing input files")
    inp.add_argument("--dry-run", action="store_true", help="only list what would be downloaded")
    inp.set_defaults(func=cmd_input)
    return parser


def main(argv: list[str]) -> int:
    # Backward compatible: `prepare.py` and `prepare.py YEAR DAY` mean `new`
    if not argv or argv[0].isdigit():
        argv = ["new", *argv]
    parser = build_parser()
    args = parser.parse_args(argv)
    if not hasattr(args, "func"):
        parser.print_help()
        return 1
    try:
        return args.func(args)
    except AocError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
