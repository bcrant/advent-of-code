from itertools import combinations
from pprint import pp


IS_TEST = False
YEAR, DAY = 2026, 3

TREE="#"
GROUND="."


def part1(items):
    """
    1. Make 2D array of input
    2. For each line, count occurrences of #. get distance between each permutation.
    3. Check each distance in all directions to find pair
    4. Shape of data could be something like
        {
            1: set(( x1,y1 , x2,y2, x3,y3, x4,y4 ))
            2: set(( x1,y1 , x2,y2, x3,y3, x4,y4 ))
        }
        or
        dictionary where each key is a coordinate position and its values is a set of equidistant points
        since points can be used in multiple squares, maybe keys are f"distance={d}|coordinate=(x,y)"

    Plan revisions:
    - We don't need to check every direction. Let's only check if a coord is a top left corner.

    """
    pp(items)

    coords = {}

    for y, row in enumerate(items):
        if TREE not in row or str(row).count(TREE) <= 1:
            continue
        for x, val in enumerate(row):
            if val == GROUND:
                continue
            curr_pos = (x, y)
            if val == TREE:
                distance = 0
                rest_of_row = row[x+1:]
                for val2 in rest_of_row:
                    distance += 1
                    if val2 == TREE:
                        k = f"point={curr_pos}|distance={distance}"
                        corners = get_four_corner_coords(curr_pos, distance)
                        if is_equidistant_square(items, corners):
                            print(f'k={k} corners={corners}')
                            coords[k] = corners
    pp(coords)
    return len(coords)


def part2(items):
    """God dammit. Check all possible rotations.
    
    Need to move the boundaries from is_equidistant_square to a common helper.
    instead of calculating the distance between squares, just try everything that is within boundaries.
    so if top right corner is down five rows and over five columns, there must exist five columns to the left
    of the top left corner for the bottom left corner to be in bounds.
    
    I ai'd this after thinking through it briefly. a lot prettier than what I would have written.
    """
    pp(items)

    trees = {
        (x, y)
        for y, row in enumerate(items)
        for x, val in enumerate(row)
        if val == TREE
    }

    squares = set()

    for a, b in combinations(trees, 2):
        ax, ay = a
        bx, by = b

        dx = bx - ax
        dy = by - ay

        # Two possible 90-degree rotations
        for sign in (-1, 1):
            px = -dy * sign
            py = dx * sign

            c = (ax + px, ay + py)
            d = (bx + px, by + py)

            if c not in trees or d not in trees:
                continue

            # Canonicalize the square to deduplicate it
            squares.add(tuple(sorted((a, b, c, d))))

    return len(squares)



def get_four_corner_coords(point: tuple[int, int], distance: int) -> list[tuple[int, int]]:
    MOVE_E = (distance, 0)
    MOVE_S = (0, distance)
    MOVE_SE = (distance, distance)
    corners = [
        point,
        move(point, MOVE_E),
        move(point, MOVE_S),
        move(point, MOVE_SE)
    ]
    return corners


def is_equidistant_square(grid: list[str], corners: list[tuple[int, int]]) -> bool:
    # Boundaries
    xb = len(grid[0])
    yb = len(grid)

    for x, y in corners:
        if x != abs(x) or y != abs(y) or x > xb or y > yb:
            # Out of bounds
            return False
        try:
            if grid[y][x] == GROUND:
                return False
        except IndexError:
            return False
    return True


def move(point: tuple[int, int], direction: tuple[int, int]) -> tuple[int, int]:
    """Apply a move in one direction"""
    result = tuple((x + y for x, y in zip(point, direction)))
    return result


def read_input(year: int, day: int) -> list:
    file_suffix = "input_test" if IS_TEST else "input" 
    with open(f"{year}/data/day{day}_{file_suffix}.txt", "r") as f:
        items = f.read().splitlines()
        return items


if __name__ == "__main__":
    items = read_input(YEAR, DAY)
    print(f"part1 answer: {part1(items)}")
    print(f"part2 answer: {part2(items)}")
