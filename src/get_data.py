import argparse
import os

from aoc import puzzle_date, request


def get_data(year=None, day=None):
    """
    Get data for day (1-25) and year (>= 2015), defaulting to today in December.
    User's session cookie is needed (puzzle inputs differ by user)
    """
    year, day = puzzle_date(year, day)
    fn = f"{year}/day{day:02}.txt"
    fp = os.path.abspath(os.path.join(os.path.dirname(__file__), "../data", fn))
    if os.path.exists(fp):
        with open(fp) as f:
            data = f.read()
    else:
        data = request(f"{year}/day/{day}/input")
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        with open(fp, "w") as f:
            f.write(data)

    return data.rstrip("\r\n")


def main():
    parser = argparse.ArgumentParser(description="Get data for Advent of Code.")
    parser.add_argument(
        "year", type=int, nargs="?", help="The year of the puzzle (default: today)."
    )
    parser.add_argument(
        "day", type=int, nargs="?", help="The day of the puzzle (default: today)."
    )
    args = parser.parse_args()

    get_data(args.year, args.day)


if __name__ == "__main__":
    main()
