import re
from dataclasses import dataclass


@dataclass
class Point:
    x: int
    y: int

    def midpoint(self, other: "Point") -> "Point":
        return Point(
            x=(self.x + other.x) // 2,
            y=(self.y + other.y) // 2,
        )

    def add(self, other: "Point") -> "Point":
        return Point(x=self.x + other.x, y=self.y + other.y)


@dataclass
class Instruction:
    name: str


@dataclass
class At(Instruction):
    position: Point


@dataclass
class Between(Instruction):
    a: str
    b: str


@dataclass
class From(Instruction):
    offset: Point
    origin_name: str


def resolve_position(
    instructions: dict[str, Instruction],
    resolved_positions: dict[str, Point],
    location_name: str,
) -> Point:
    if location_name in resolved_positions:
        return resolved_positions[location_name]

    match instructions[location_name]:
        case At(name, position):
            pass
        case Between(name, location_a, location_b):
            point_a = resolve_position(instructions, resolved_positions, location_a)
            point_b = resolve_position(instructions, resolved_positions, location_b)
            position = point_a.midpoint(point_b)
        case From(name, offset, origin_name):
            origin = resolve_position(instructions, resolved_positions, origin_name)
            position = origin.add(offset)
        case _:
            raise ValueError(f"Cannot process location for {location_name}")
    resolved_positions[name] = position
    return position


def part_one(instructions: dict[str, Instruction]) -> str:
    resolved_positions = dict()
    shovel_position = resolve_position(instructions, resolved_positions, "SHOVEL")
    return f"{shovel_position.x},{shovel_position.y}"


def part_two(instructions: dict[str, Instruction]):
    return -1


def parse_input(filename: str) -> dict[str, Instruction]:
    at_re = re.compile(r"(\w+) is at ([+-]?\d+),([+-]?\d+)")
    from_re = re.compile(r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)")
    between_re = re.compile(r"(\w+) is between (\w+) and (\w+)")

    instructions = []
    with open(filename) as f:
        for raw_line in f:
            line = raw_line.strip()
            if not line:
                continue

            if m := at_re.fullmatch(line):
                name, x, y = m.groups()
                instructions.append(At(name, Point(int(x), int(y))))
            elif m := from_re.fullmatch(line):
                name, dx, dy, ref = m.groups()
                instructions.append(From(name, Point(int(dx), int(dy)), ref))
            elif m := between_re.fullmatch(line):
                name, a, b = m.groups()
                instructions.append(Between(name, a, b))
            else:
                raise ValueError(f"Cannot process : {line}")
    return {instruction.name: instruction for instruction in instructions}


def main():
    instructions = parse_input("input_part_1.txt")
    result_1 = part_one(instructions)
    print(f"Result part 1: {result_1}")

    instructions = parse_input("input_part_2.txt")
    result_2 = part_two(instructions)
    print(f"Result part 2: {result_2}")


if __name__ == "__main__":
    main()
