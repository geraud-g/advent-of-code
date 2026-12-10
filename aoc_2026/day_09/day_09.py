from collections.abc import Iterator
from enum import StrEnum


class Tile(StrEnum):
    TOP_LEFT = "F"
    TOP_RIGHT = "7"
    BOTTOM_LEFT = "L"
    BOTTOM_RIGHT = "J"
    OBSTRUCTION = "#"
    DAMAGED = "."
    VERTICAL = "|"
    HORIZONTAL = "-"

    @staticmethod
    def possible_values() -> Iterator["Tile"]:
        yield Tile.TOP_LEFT
        yield Tile.TOP_RIGHT
        yield Tile.BOTTOM_LEFT
        yield Tile.BOTTOM_RIGHT
        yield Tile.VERTICAL
        yield Tile.HORIZONTAL


type Grid = list[list[Tile]]


def print_grid(grid: Grid) -> None:
    for row in grid:
        print("".join(row))
    print()


def get_surounding_coords(y: int, x: int) -> Iterator[tuple[int, int]]:
    yield y - 1, x
    yield y + 1, x
    yield y, x - 1
    yield y, x + 1


def is_valid_value(grid: Grid, y: int, x: int, value: Tile) -> bool:  # noqa: PLR0911
    up = grid[y - 1][x]
    down = grid[y + 1][x]
    left = grid[y][x - 1]
    right = grid[y][x + 1]

    # Tiles that connect toward this tile from each side
    from_above = (Tile.TOP_LEFT, Tile.TOP_RIGHT, Tile.VERTICAL)
    from_below = (Tile.BOTTOM_LEFT, Tile.BOTTOM_RIGHT, Tile.VERTICAL)
    from_left = (Tile.HORIZONTAL, Tile.TOP_LEFT, Tile.BOTTOM_LEFT)
    from_right = (Tile.HORIZONTAL, Tile.TOP_RIGHT, Tile.BOTTOM_RIGHT)

    match value:
        case Tile.TOP_LEFT:
            return (
                (right in from_right or right == Tile.DAMAGED)
                and (down in from_below or down == Tile.DAMAGED)
                and left not in from_left
                and up not in from_above
            )
        case Tile.TOP_RIGHT:
            return (
                (left in from_left or left == Tile.DAMAGED)
                and (down in from_below or down == Tile.DAMAGED)
                and right not in from_right
                and up not in from_above
            )
        case Tile.BOTTOM_LEFT:
            return (
                (right in from_right or right == Tile.DAMAGED)
                and (up in from_above or up == Tile.DAMAGED)
                and left not in from_left
                and down not in from_below
            )
        case Tile.BOTTOM_RIGHT:
            return (
                (left in from_left or left == Tile.DAMAGED)
                and (up in from_above or up == Tile.DAMAGED)
                and right not in from_right
                and down not in from_below
            )
        case Tile.VERTICAL:
            return (
                (up in from_above or up == Tile.DAMAGED)
                and (down in from_below or down == Tile.DAMAGED)
                and left not in from_left
                and right not in from_right
            )
        case Tile.HORIZONTAL:
            return (
                (left in from_left or left == Tile.DAMAGED)
                and (right in from_right or right == Tile.DAMAGED)
                and up not in from_above
                and down not in from_below
            )
    return False


def solve_grid(grid: Grid, y: int, x: int) -> None:
    tile_value = grid[y][x]
    if tile_value != Tile.DAMAGED:
        return

    valid_values = 0
    last_possible_value = Tile.DAMAGED
    for possible_value in Tile.possible_values():
        if is_valid_value(grid, y, x, possible_value):
            valid_values += 1
            last_possible_value = possible_value

    if valid_values == 1:
        grid[y][x] = last_possible_value
        for dy, dx in get_surounding_coords(y, x):
            solve_grid(grid, dy, dx)


def is_closed_loop(grid: Grid) -> bool:
    start_y, start_x = 1, 1
    visited = set()
    raise NotImplementedError


def solve_grid_full(grid: Grid) -> bool:
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            tile_value = grid[y][x]
            if tile_value == Tile.DAMAGED:
                for possible_value in Tile.possible_values():
                    if is_valid_value(grid, y, x, possible_value):
                        grid[y][x] = possible_value
                        # for dy, dx in get_surounding_coords(y, x):
                        solved = solve_grid_full(grid)
                        if solved:
                            return True
                        else:
                            grid[y][x] = tile_value
                if grid[y][x] == Tile.DAMAGED:
                    return False

    return is_closed_loop(grid)


def get_score(grid: Grid) -> int:
    score = 0
    scores = {
        Tile.VERTICAL: 2,
        Tile.HORIZONTAL: 3,
        Tile.TOP_LEFT: 5,
        Tile.TOP_RIGHT: 7,
        Tile.BOTTOM_LEFT: 11,
        Tile.BOTTOM_RIGHT: 13,
    }
    for y, line in enumerate(grid):
        for x, value in enumerate(line):
            if value in scores:
                # Don't forget the additional border lines !
                score += scores[value] * (1 + (x - 1) * 1000 + (y - 1))
    return score


def part_one(grid: Grid) -> int:
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            tile_value = grid[y][x]
            if tile_value == Tile.DAMAGED:
                solve_grid(grid, y, x)
    return get_score(grid)


def part_two(grid: Grid) -> int:
    solve_grid_full(grid)
    return get_score(grid)


def parse_input(filename: str) -> Grid:
    with open(filename) as f:
        lines = f.read().strip().splitlines()

    width = len(lines[0]) + 2
    # Padding the borders exempt us from checking the out of bound index
    border = [Tile.OBSTRUCTION] * width
    grid = [border]
    for line in lines:
        grid.append(
            [Tile.OBSTRUCTION] + [Tile(char) for char in line] + [Tile.OBSTRUCTION]
        )
    grid.append(list(border))
    return grid


def main():
    grid = parse_input("input_part_1.txt")
    result_1 = part_one(grid)
    print(f"Result part 1: {result_1}")

    grid = parse_input("input_part_2.txt")
    result_2 = part_two(grid)
    print(f"Result part 2: {result_2}")


if __name__ == "__main__":
    main()
