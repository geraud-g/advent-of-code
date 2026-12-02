from collections import Counter
from math import prod


def part_one(boxes: list[int]):
    most_common = Counter(boxes).most_common(3)
    return prod([n[0] for n in most_common])


def part_two(boxes: list[int]):
    least_common = Counter(boxes).most_common()[:-4:-1]
    return prod([n[0] for n in least_common])


def parse_input(filename: str) -> list[int]:
    with open(filename) as f:
        return [int(n) for n in f.readlines()]


def main():
    boxes = parse_input("input_part_1.txt")
    result_1 = part_one(boxes)
    print(f"Result part 1: {result_1}")

    boxes = parse_input("input_part_2.txt")
    result_2 = part_two(boxes)
    print(f"Result part 2: {result_2}")


if __name__ == "__main__":
    main()
