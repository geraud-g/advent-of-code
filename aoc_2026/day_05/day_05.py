from collections import deque
from dataclasses import dataclass


class Instruction:
    pass


@dataclass
class Append(Instruction):
    value: int


@dataclass
class Multiply(Instruction):
    value: int


@dataclass
class Divide(Instruction):
    value: int


@dataclass
class Replace(Instruction):
    a: int
    b: int


@dataclass
class Oct(Instruction):
    pass


@dataclass
class Backspace(Instruction):
    pass


def get_instruction_result(instruction: Instruction, number: int) -> int:
    match instruction:
        case Append(value):
            return (number * 10) + value  # All numbers are below 10
        case Multiply(value):
            return number * value
        case Divide(value):
            return number // value
        case Replace(value_a, value_b):
            return int(str(number).replace(str(value_a), str(value_b)))
        case Oct():
            return int(format(number, "o"))
        case Backspace():
            return int(str(number)[:-1] or "0")
        case _:
            raise ValueError(f"Cannot process {instruction}")


def populate_numbers_for_part_one(
    instructions: list[Instruction],
    numbers: set[int],
    current_depth: int,
    current_number: int,
):
    if current_depth == 3:
        return
    for instruction in instructions:
        number = get_instruction_result(instruction, current_number)
        numbers.add(number)
        populate_numbers_for_part_one(instructions, numbers, current_depth + 1, number)


def part_one(instructions: list[Instruction]) -> int:
    numbers = set()
    populate_numbers_for_part_one(instructions, numbers, 0, 0)
    return sum(numbers)


def part_two(instructions: list[Instruction]) -> int:
    numbers = set()
    stack = deque([0])

    while stack:
        current_number = stack.pop()
        for instruction in instructions:
            number = get_instruction_result(instruction, current_number)
            if number < 10000 and number not in numbers:
                numbers.add(number)
                stack.append(number)
    return sum(numbers)


def parse_input(filename: str) -> list[Instruction]:
    instructions = []
    with open(filename) as f:
        for value in f.read().split():
            if value == "[bksp]":
                instructions.append(Backspace())
            elif value == "[oct]":
                instructions.append(Oct())
            elif value.startswith("[/"):
                instructions.append(Divide(int(value[2:-1])))
            elif value.startswith("[*"):
                instructions.append(Multiply(int(value[2:-1])))
            elif "->" in value:
                values = value.split("->")
                value_a = int(values[0][1:])
                value_b = int(values[1][:-1])
                instructions.append(Replace(value_a, value_b))
            else:
                instructions.append(Append(int(value[1:-1])))
    return instructions


def main():
    instructions = parse_input("input_part_1.txt")
    result_1 = part_one(instructions)
    print(f"Result part 1: {result_1}")

    instructions = parse_input("input_part_2.txt")
    result_2 = part_two(instructions)
    print(f"Result part 2: {result_2}")


if __name__ == "__main__":
    main()
