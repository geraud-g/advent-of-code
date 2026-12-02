def get_traveled_distance(program: list[int]) -> int:
    traveled_distance = 0
    current_index = 0

    for destination in program:
        if destination > current_index:
            traveled_distance += destination - current_index
        else:
            traveled_distance += 6 - (current_index - destination)
        current_index = destination
    return traveled_distance


def part_one(program: list[int]) -> int:
    return get_traveled_distance(program)


def part_two(program: list[int]) -> int:
    program = sorted(program, reverse=True, key=lambda n: 6 if n == 0 else n)
    return get_traveled_distance(program)


def parse_input(filename: str) -> list[int]:
    letters = ("r", "o", "y", "g", "b", "v")
    with open(filename) as f:
        return [letters.index(c) for c in f.read().strip()]


def main():
    program = parse_input("input_part_1.txt")
    result_1 = part_one(program)
    print(f"Result part 1: {result_1}")

    program = parse_input("input_part_2.txt")
    result_2 = part_two(program)
    print(f"Result part 2: {result_2}")


if __name__ == "__main__":
    main()
