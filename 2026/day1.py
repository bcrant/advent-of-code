import math
from collections import Counter
from pprint import pp


IS_TEST = False
YEAR, DAY = 2026, 1


def part1(items):
    pp(items)

    c = Counter(items)
    top3 = dict(sorted(dict(c).items(), key=lambda item: item[1], reverse=True)[0:3])
    ans = math.prod((int(i) for i in top3.keys()))
    return ans


def part2(items):
    pp(items)
    
    c = Counter(items)
    btm3 = dict(sorted(dict(c).items(), key=lambda item: item[1])[0:3])
    pp(btm3)
    ans = math.prod((int(i) for i in btm3.keys()))
    return ans


def read_input(year: int, day: int) -> list:
    file_suffix = "input_test" if IS_TEST else "input" 
    with open(f"{year}/data/day{day}_{file_suffix}.txt", "r") as f:
        items = f.read().splitlines()
        return items


if __name__ == "__main__":
    items = read_input(YEAR, DAY)
    # print(f"part1 answer: {part1(items)}")
    # print(f"part1 answer test: {part1(items)} == expected 186276 {part1(items) == 186276}")
    print(f"part2 answer: {part2(items)}")
    print(f"part2 answer test: {part2(items)} == expected 193050 {part2(items) == 193050}")


