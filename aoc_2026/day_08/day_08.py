from dataclasses import dataclass


@dataclass
class PasswordDescription:
    seed: str
    start: int
    lenght: int


def part_one(password_description: PasswordDescription) -> str:
    password = list(password_description.seed)
    min_password_len = password_description.start + password_description.lenght
    current_step = 0
    while len(password) < min_password_len:
        new_password = (
            password + password[current_step : current_step + current_step + 1][::-1]
        )
        password = new_password
        current_step += 1
    return "".join(
        password[
            password_description.start - 1 : password_description.start
            - 1
            + password_description.lenght
        ]
    )


def part_two(password_description: PasswordDescription) -> str:
    return "Unimplemented yet"


def parse_input(filename: str):
    with open(filename) as f:
        content = f.read().split()
        seed = content[1]
        start = int(content[4])
        length = int(content[7])
    return PasswordDescription(seed, start, length)


def main():
    password_description = parse_input("input_part_1.txt")
    result_1 = part_one(password_description)
    print(f"Result part 1: {result_1}")

    password_description = parse_input("input_part_2.txt")
    result_2 = part_two(password_description)
    print(f"Result part 2: {result_2}")


if __name__ == "__main__":
    main()
