import math
import re
from dataclasses import dataclass


@dataclass
class Moon:
    x: int
    y: int
    z: int
    vx: int
    vy: int
    vz: int

    def update_velocities(self, other: "Moon"):
        if self.x > other.x:
            self.vx -= 1
            other.vx += 1
        elif self.x < other.x:
            self.vx += 1
            other.vx -= 1
        if self.y > other.y:
            self.vy -= 1
            other.vy += 1
        elif self.y < other.y:
            self.vy += 1
            other.vy -= 1
        if self.z > other.z:
            self.vz -= 1
            other.vz += 1
        elif self.z < other.z:
            self.vz += 1
            other.vz -= 1

    def update_position(self):
        self.x += self.vx
        self.y += self.vy
        self.z += self.vz

    @property
    def pot(self):
        return abs(self.x) + abs(self.y) + abs(self.z)

    @property
    def kin(self):
        return abs(self.vx) + abs(self.vy) + abs(self.vz)

    @property
    def total(self):
        return self.pot * self.kin


def iter_one_cycle(moons: list[Moon]):
    for idx, moon in enumerate(moons):
        for other_moon in moons[idx + 1 :]:
            moon.update_velocities(other_moon)
    for moon in moons:
        moon.update_position()


def part_one(moons: list[Moon]) -> int:
    for _ in range(1000):
        iter_one_cycle(moons)
    return sum(moon.total for moon in moons)


def part_two(moons: list[Moon]) -> int:
    cycle_x = None
    cycle_y = None
    cycle_z = None
    states_x = [(m.x, m.vx) for m in moons]
    states_y = [(m.y, m.vy) for m in moons]
    states_z = [(m.z, m.vz) for m in moons]

    for n in range(1, 1_000_000):
        iter_one_cycle(moons)
        if cycle_x is not None and cycle_y is not None and cycle_z is not None:
            break
        if cycle_x is None:
            new_x_state = [(m.x, m.vx) for m in moons]
            if new_x_state == states_x:
                cycle_x = n

        if cycle_y is None:
            new_y_state = [(m.y, m.vy) for m in moons]
            if new_y_state == states_y:
                cycle_y = n

        if cycle_z is None:
            new_z_state = [(m.z, m.vz) for m in moons]
            if new_z_state == states_z:
                cycle_z = n
    else:
        raise ValueError("No solution found")
    return math.lcm(cycle_x, cycle_y, cycle_z)


def parse_input(filename: str):
    match_moon = re.compile(r"<x=([-\d]+), y=([-\d]+), z=([-\d]+)")
    moons = []
    with open(filename) as f:
        for line in f.readlines():
            if match := match_moon.match(line):
                moons.append(
                    Moon(
                        int(match.group(1)),
                        int(match.group(2)),
                        int(match.group(3)),
                        0,
                        0,
                        0,
                    )
                )
            else:
                raise ValueError(f"Cannot parse `{line}`")
    return moons


def main():
    moons = parse_input("input_part_1.txt")
    result_1 = part_one(moons)
    print(f"Result part 1: {result_1}")

    moons = parse_input("input_part_2.txt")
    result_2 = part_two(moons)
    print(f"Result part 2: {result_2}")


if __name__ == "__main__":
    main()
