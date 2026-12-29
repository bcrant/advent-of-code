from collections import Counter
from copy import deepcopy
from pprint import pp


IS_TEST = False
YEAR, DAY = 2026, 2


def part1(items):
    waypoints = list(items[0])
    program = deepcopy(waypoints)
    print(f'waypoints {type(waypoints)}: {waypoints}')
    seq = "roygbv" * (len(program) + 1)
    print(f'seq {type(seq)}: {seq}')
    distance = 0
    last_idx = 0
    seen = []
    for idx, val in enumerate(seq):
        if len(seen) == len(program):
            return distance
        if idx == 0:
            continue
        if val == waypoints[0]:
            seen.append(waypoints[0])
            distance += idx - last_idx
            waypoints.pop(0)
            last_idx = idx
        print(f"idx={idx} val={val}")
    return distance


def part2(items):
    pp(items)
    waypoints = list(items[0])
    optimal_order = "rvbgyo"
    waypoints_counter = dict(Counter(waypoints))
    print(f'waypoints_counter {type(waypoints_counter)}: {waypoints_counter}')
    waypoints_ordered = ""
    for color in optimal_order:
        if color in waypoints_counter:
            waypoints_ordered += color * waypoints_counter[color]
    return part1([waypoints_ordered, None])
    

def read_input(year: int, day: int) -> list:
    file_suffix = "input_test" if IS_TEST else "input" 
    with open(f"{year}/data/day{day}_{file_suffix}.txt", "r") as f:
        items = f.read().splitlines()
        return items


if __name__ == "__main__":
    items = read_input(YEAR, DAY)
    # print(f"part1 answer: {part1(items)}")
    # print(f"part1 answer test: {part1(items)} {part1(items) == 11} 'program=roygbv would travel a total distance of 11.' ")
    # print(f"part1 answer test: {part1(items)} {part1(items) == 30} 'program=vbgyor would travel a total distance of 30.' ")
    # print(f"part1 answer test: {part1(items)} {part1(items) == 35} 'program=vvvvvv would travel a total distance of 35.' ")

    print(f"part2 answer: {part2(items)}")
