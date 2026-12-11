from collections import deque
from collections.abc import Iterator
from dataclasses import dataclass
from enum import StrEnum
from math import prod


@dataclass(frozen=True)
class Point:
    y: int
    x: int


class Tile(StrEnum):
    PATH = "."
    CRYSTAL = "#"
    ROBOT = "@"
    SHELTER = "S"


@dataclass
class Region:
    grid: list[list[Tile]]
    robots: list[Point]


def get_path_len(
    came_from: dict[Point, Point | None], current_point: Point | None
) -> int:
    path = 0
    while current_point is not None:
        path += 1
        current_point = came_from[current_point]
    return path - 1


def walkable_neighbours(region: Region, center: Point) -> Iterator[Point]:
    neighbours = (
        Point(y=center.y - 1, x=center.x),
        Point(y=center.y + 1, x=center.x),
        Point(y=center.y, x=center.x - 1),
        Point(y=center.y, x=center.x + 1),
    )
    for neighbour in neighbours:
        if region.grid[neighbour.y][neighbour.x] != Tile.CRYSTAL:
            yield neighbour


def distance_to_nearest_shelter(region: Region, start: Point) -> int:
    queue = deque([start])
    came_from: dict[Point, Point | None] = {start: None}
    while queue:
        current_point = queue.popleft()
        current_tile = region.grid[current_point.y][current_point.x]
        if current_tile == Tile.SHELTER:
            return get_path_len(came_from, current_point)

        for neighbour in walkable_neighbours(region, current_point):
            if neighbour not in came_from:
                came_from[neighbour] = current_point
                queue.append(neighbour)
    raise ValueError("No path found")


def part_one(regions: list[Region]) -> int:
    min_instructions = []
    for region in regions:
        region_min_instructions = sum(
            distance_to_nearest_shelter(region, robot) for robot in region.robots
        )
        min_instructions.append(region_min_instructions)
    return prod(min_instructions)


def all_in_shelter(region: Region, points: tuple[Point, ...]) -> bool:
    return all(region.grid[point.y][point.x] == Tile.SHELTER for point in points)


def walkable_neighbours_2(
    region: Region, centers: tuple[Point, ...]
) -> Iterator[tuple[Point, ...]]:
    deltas = (
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1),
    )
    for dy, dx in deltas:
        moved = False
        new_robots = []
        for robot in centers:
            new_pos = Point(y=robot.y + dy, x=robot.x + dx)
            new_pos_value = region.grid[new_pos.y][new_pos.x]
            if new_pos_value != Tile.CRYSTAL and new_pos != robot:
                moved = True
                new_robots.append(new_pos)
            else:
                new_robots.append(robot)
        if moved:
            yield tuple(new_robots)


def distance_to_nearest_shelters(region: Region) -> int:
    start = tuple(region.robots)
    queue = deque([start])
    came_from: dict[tuple[Point, ...], tuple[Point, ...] | None] = {start: None}
    while queue:
        current_points = queue.popleft()
        if all_in_shelter(region, current_points):
            return get_path_len(came_from, current_points)

        for neighbour in walkable_neighbours_2(region, current_points):
            if neighbour not in came_from:
                came_from[neighbour] = current_points
                queue.append(neighbour)
    for line in region.grid:
        print("".join(line))
    print(came_from)
    raise ValueError("No path found")


def part_two(regions: list[Region]) -> int:
    """TODO LIST:
    - 1d grid, and int instead of point (y * width + x)
    - count path directly instead of came_from
    - A* ?
    """

    min_instructions = []
    for region in regions:
        region_min_instructions = distance_to_nearest_shelters(region)
        min_instructions.append(region_min_instructions)
    print(min_instructions)
    return prod(min_instructions)


def parse_input(filename: str) -> list[Region]:
    with open(filename) as f:
        blocks = f.read().strip().split("\n\n")

    regions: list[Region] = []
    for block in blocks:
        grid: list[list[Tile]] = []
        robots: list[Point] = []
        for y, line in enumerate(block.splitlines()):
            row = [Tile(c) for c in line]
            for x, tile in enumerate(row):
                if tile == Tile.ROBOT:
                    robots.append(Point(y, x))
            grid.append(row)
        regions.append(Region(grid, robots))

    return regions


def main() -> None:
    regions = parse_input("input_part_1.txt")
    result_1 = part_one(regions)
    print(f"Result part 1: {result_1}")

    regions = parse_input("input_part_2.txt")
    result_2 = part_two(regions)
    print(f"Result part 2: {result_2}")


if __name__ == "__main__":
    main()
