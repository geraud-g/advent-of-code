import time
from enum import IntEnum

from lib.intcode import Process


class Tile(IntEnum):
    EMPTY = 0
    WALL = 1
    BLOCK = 2
    PADDLE = 3
    BALL = 4

    def __repr__(self):
        return {
            Tile.EMPTY: " ",
            Tile.WALL: "█",
            Tile.BLOCK: "▒",
            Tile.PADDLE: "▀",
            Tile.BALL: "●",
        }[self]

    def __str__(self):
        return self.__repr__()


class Joystick(IntEnum):
    LEFT = -1
    NEUTRAL = 0
    RIGHT = 1


def _print_board(board: list[list[Tile]]):
    time.sleep(0.03)
    print("\33[2J\033[H", end="")
    for line in board:
        print(*line, sep="")


def part_one(intcode: list[int]) -> int:
    bricks_nbr = 0
    program = Process(intcode, [])
    output = []
    for _ in range(1_000_000):
        program.run_until_output()
        if program.exited:
            break
        output.append(program.get_output())
        if len(output) == 3:
            if output[2] == Tile.BLOCK:
                bricks_nbr += 1
            output = []
    return bricks_nbr


def _update_board(
    program: Process, board: list[list[Tile]]
) -> tuple[int, int | None, int | None]:
    output = []
    score = -1
    paddle_x = None
    ball_x = None
    for _ in range(1_000_000):
        program.run_until_interaction()
        if program.exited:
            break
        if program.waiting_for_input:
            break
        output.append(program.get_output())
        if len(output) == 3:
            output_x, output_y, output_value = output
            if output_x == -1 and output_y == 0:
                score = output_value
            else:
                board[output_y][output_x] = Tile(output_value)
                if output_value == Tile.PADDLE:
                    paddle_x = output_x
                elif output_value == Tile.BALL:
                    ball_x = output_x
            output = []
    return score, paddle_x, ball_x


def part_two(intcode: list[int]) -> int:
    intcode[0] = 2
    paddle_x = 0
    ball_x = 0
    program = Process(intcode, [])
    board = [[Tile.EMPTY] * 37 for _ in range(26)]
    score, new_paddle_x, new_ball_x = _update_board(program, board)

    while not program.exited:
        if paddle_x < ball_x:
            program.add_input(Joystick.RIGHT)
        elif paddle_x > ball_x:
            program.add_input(Joystick.LEFT)
        else:
            program.add_input(Joystick.NEUTRAL)
        score, new_paddle_x, new_ball_x = _update_board(program, board)
        if new_paddle_x is not None:
            paddle_x = new_paddle_x
        if new_ball_x is not None:
            ball_x = new_ball_x

    return score


def parse_input(filename: str) -> list[int]:
    with open(filename) as f:
        return [int(c) for c in f.readline().split(",")]


def main():
    data = parse_input("input_part_1.txt")
    result_1 = part_one(data)
    print(f"Result part 1: {result_1}")

    data = parse_input("input_part_2.txt")
    result_2 = part_two(data)
    print(f"Result part 2: {result_2}")


if __name__ == "__main__":
    main()
