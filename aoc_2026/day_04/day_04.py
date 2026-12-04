from itertools import batched

WILDCARD: str = "?"


def repeats_every(barcode: str, instruction_count: int) -> bool:
    instructions = WILDCARD * instruction_count

    for chunk in batched(barcode, instruction_count, strict=False):
        merged = []

        for last, current in zip(instructions, chunk, strict=False):
            if last == WILDCARD:
                merged.append(current)
            elif current in (WILDCARD, last):
                merged.append(last)
            else:
                return False
        instructions = merged
    return True


def get_min_instructions_count(barcode: str) -> int:
    for instruction_count in range(1, len(barcode)):
        if repeats_every(barcode, instruction_count):
            return instruction_count
    return len(barcode)


def part_one(barcodes: list[str]) -> int:
    return sum(map(get_min_instructions_count, barcodes))


def part_two(barcodes: list[str]) -> int:
    return get_min_instructions_count("".join(barcodes))


def parse_input(filename: str) -> list[str]:
    with open(filename) as f:
        return [line.strip() for line in f.readlines()]


def main():
    barcodes = parse_input("input_part_1.txt")
    result_1 = part_one(barcodes)
    print(f"Result part 1: {result_1}")

    barcodes = parse_input("input_part_2.txt")
    result_2 = part_two(barcodes)
    print(f"Result part 2: {result_2}")


if __name__ == "__main__":
    main()
