from collections import defaultdict, deque
from math import sqrt


def bfs(lights: dict[int, list[int]], start: int) -> dict[int, int]:
    queue = deque([start])
    dist = {start: 0}

    while queue:
        current_light = queue.popleft()
        for neighbour in lights[current_light]:
            if neighbour not in dist:
                dist[neighbour] = dist[current_light] + 1
                queue.append(neighbour)
    return dist


def part_one(lights: dict[int, list[int]]) -> int:
    corners = [light for light, neighbours in lights.items() if len(neighbours) == 2]
    side = int(sqrt(len(lights)))

    center_score = defaultdict(int)
    for corner in corners:
        dist_from_corner = bfs(lights, corner)
        for light, distance in dist_from_corner.items():
            if distance == side - 1:
                center_score[light] += 1
    return max(center_score, key=lambda light: center_score[light])


def part_two(lights: dict[int, list[int]]) -> int:
    return -1


def parse_input(filename: str) -> dict[int, list[int]]:
    lights = defaultdict(list)
    with open(filename) as f:
        for line in f.readlines():
            left, right = line.strip().split("-")
            light_id = int(left)
            light_ids = [int(v) for v in right.split(",")]
            lights[light_id].extend(light_ids)
            for v in light_ids:
                lights[v].append(light_id)
    return lights


def main():
    lights = parse_input("input_part_1.txt")
    result_1 = part_one(lights)
    print(f"Result part 1: {result_1}")

    lights = parse_input("input_part_2.txt")
    result_2 = part_two(lights)
    print(f"Result part 2: {result_2}")


if __name__ == "__main__":
    main()
