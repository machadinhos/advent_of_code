import sys
from math import gcd
from pathlib import Path


def get_x_y(line: str) -> (int, int):
    x = int(line[line.find("X") + 2 : line.find(",")])
    y = int(line[line.find("Y") + 2 :])
    return x, y


def load_data() -> list[((int, int), (int, int), (int, int))]:
    machines = [section.splitlines() for section in Path("input_data.txt").read_text().split("\n\n")]
    return [(get_x_y(section[0]), get_x_y(section[1]), get_x_y(section[2])) for section in machines]


def can_arrive_to_result(a: int, b: int, target: int) -> bool:
    return target % gcd(a, b) == 0


def get_best_combinations(a: int, b: int, target: int) -> set[(int, int)]:
    g = gcd(a, b)

    a, b, target = a // g, b // g, target // g

    combinations = set()

    x = 0
    while a * x <= target:
        remaining = target - a * x
        if remaining % b == 0:  # Check if the remaining part is divisible by b
            y = remaining // b
            combinations.add((x, y))
        x += 1

    return combinations


def get_result(machines: list[((int, int), (int, int), (int, int))]) -> int:
    button_a_cost = 3
    button_b_cost = 1

    result = 0
    for button_a, button_b, prize in machines:
        ax, ay = button_a
        bx, by = button_b
        px, py = prize

        if can_arrive_to_result(ax, bx, px) and can_arrive_to_result(ay, by, py):
            possible_solves = get_best_combinations(ax, bx, px) & get_best_combinations(ay, by, py)
            best_solve = sys.maxsize
            for x, y in possible_solves:
                # if x > 100 or y > 100:
                #     continue
                cost = button_a_cost * x + button_b_cost * y
                best_solve = min(cost, best_solve)

            if best_solve < sys.maxsize:
                result += best_solve

    return result
