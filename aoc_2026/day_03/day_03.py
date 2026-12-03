TREE: bool = True
GROUND: bool = False


def is_square(grid: list[list[bool]], side: int, y: int, x: int) -> bool:
    return (
        grid[y][x] == TREE
        and grid[y][x + side] == TREE
        and grid[y + side][x] == TREE
        and grid[y + side][x + side] == TREE
    )


def part_one(grid: list[list[bool]]):
    squares = 0
    grid_size = len(grid)

    for side in range(1, grid_size):
        for y in range(0, (grid_size - side)):
            for x in range(0, (grid_size - side)):
                if is_square(grid, side, y, x):
                    squares += 1
    return squares


def get_squares_with_rotation(grid: list[list[bool]], side: int, y: int, x: int) -> int:
    count = 0
    for offset in range(side):
        if (
            grid[y][x + offset] == TREE
            and grid[y + offset][x + side] == TREE
            and grid[y + side - offset][x] == TREE
            and grid[y + side][x + side - offset] == TREE
        ):
            count += 1
    return count


def part_two(grid: list[list[bool]]):
    squares = 0
    grid_size = len(grid)

    for side in range(1, grid_size):
        for y in range(0, (grid_size - side)):
            for x in range(0, (grid_size - side)):
                squares += get_squares_with_rotation(grid, side, y, x)
    return squares


def parse_input(filename: str) -> list[list[bool]]:
    grid = []
    with open(filename) as f:
        for line in f.readlines():
            grid.append([c == "#" for c in line.strip()])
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
