import operator
from collections.abc import Callable
from dataclasses import dataclass


@dataclass(frozen=True)
class Acc:
    positive: bool


type Value = int | Acc


@dataclass
class Comparaison:
    op: Callable[[int, int], bool]
    value: int

    def eval(self, acc: int) -> bool:
        return self.op(acc, self.value)


@dataclass
class Node:
    value_a: Value
    value_b: Value
    condition: Comparaison | None


def eval_value(value: Value, acc: int) -> int:
    match value:
        case Acc(positive=True):
            return acc
        case Acc(positive=False):
            return -acc
        case int(n):
            return n
        case _:
            raise ValueError(value)  # Not reachable


def eval_instruction(instruction: Node, acc: int) -> int | None:
    condition = instruction.condition
    if condition is not None and not condition.eval(acc):
        return None
    return eval_value(instruction.value_a, acc) + eval_value(instruction.value_b, acc)


def part_one(instructions: list[Node]) -> int:
    acc = 2026
    for instruction in instructions:
        if instruction_result := eval_instruction(instruction, acc):
            acc = instruction_result
    return acc


def part_two(instructions: list[Node]) -> int:
    return -1


def parse_input(filename: str) -> list[Node]:
    ops = {"<": operator.lt, ">": operator.gt}
    nodes: list[Node] = []
    with open(filename) as f:
        for line in f:
            tokens = line.split()
            if not tokens:
                continue
            _, _, a, sign, b, *rest = tokens
            value_a: Value = Acc(positive=True) if a == "acc" else int(a)
            if b == "acc":
                value_b: Value = Acc(positive=(sign == "+"))
            else:
                value_b = int(b) if sign == "+" else -int(b)
            condition = None
            if rest:
                _, _, cmp, y = rest
                condition = Comparaison(ops[cmp], int(y))
            nodes.append(Node(value_a, value_b, condition))
    return nodes


def main() -> None:
    instructions = parse_input("input_part_1.txt")
    result_1 = part_one(instructions)
    print(f"Result part 1: {result_1}")

    instructions = parse_input("input_part_2.txt")
    result_2 = part_two(instructions)
    print(f"Result part 2: {result_2}")


if __name__ == "__main__":
    main()
