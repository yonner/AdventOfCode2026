"""Testable version of the dial puzzle solution in testExample2.py."""

from itertools import count
from pathlib import Path

TOP_POSITION = 0
SECOND_POSITION = 1
THIRD_POSITION = 2

def getTopThreeNumbersAndMultiply(countDictionary):

    answer = countDictionary[TOP_POSITION][0] * countDictionary[SECOND_POSITION][0] * countDictionary[THIRD_POSITION][0]

    return answer

def by_count(item):
    """Return the count from a (key, count) pair."""
    return item[1]

def solve_1(lines, direction):
    count = {}

    for line in lines:
        numberIndex = int(line)

        doesItExist = count.get(numberIndex, 0)
        if doesItExist > 0:
            count[numberIndex] += 1
        else:
            count[numberIndex] = 1

    sorted_count = sorted(count.items(), key=by_count, reverse=direction)

    return getTopThreeNumbersAndMultiply(sorted_count)


def solve_2(lines):
    """Part 2 is not solved yet."""
    return solve_1(lines, direction=False)


def main(file_path):
    lines = Path(file_path).read_text(encoding="utf-8").splitlines()
    print(f"Part 1 Answer: {solve_1(lines, direction=True)}")
    print(f"Part 2 Answer: {solve_2(lines)}")


if __name__ == "__main__":
    main(Path.cwd() / "input.txt")
