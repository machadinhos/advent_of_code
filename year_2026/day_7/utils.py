import re
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path


@dataclass(frozen=True, slots=True)
class BetweenInstruction:
    points: tuple[str, str]


@dataclass(frozen=True, slots=True)
class FromInstruction:
    point: str
    x: int
    y: int


@dataclass(frozen=True, slots=True)
class IsAtInstruction:
    x: int
    y: int


Instruction = BetweenInstruction | FromInstruction | IsAtInstruction

IS_AT_RE = re.compile(r"(\w+) is at (-?\d+),(-?\d+)")
FROM_RE = re.compile(r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)")
BETWEEN_RE = re.compile(r"(\w+) is between (\w+) and (\w+)")

Equation = tuple[dict[str, Fraction], Fraction]


def load_data() -> list[str]:
    return Path("input_data.txt").read_text().splitlines()


def parse_line(line: str) -> tuple[str, Instruction]:
    if m := IS_AT_RE.fullmatch(line):
        point, x, y = m.groups()
        return point, IsAtInstruction(int(x), int(y))
    if m := FROM_RE.fullmatch(line):
        point, dx, dy, other = m.groups()
        return point, FromInstruction(other, int(dx), int(dy))
    if m := BETWEEN_RE.fullmatch(line):
        point, a, b = m.groups()
        return point, BetweenInstruction((a, b))

    raise ValueError(f"Unrecognised instruction: {line!r}")


def to_equation(name: str, instruction: Instruction, axis: int) -> Equation:
    coefficients: dict[str, Fraction] = {}

    def add(var: str, coefficient: int) -> None:
        coefficients[var] = coefficients.get(var, Fraction(0)) + coefficient

    match instruction:
        case IsAtInstruction(x, y):
            add(name, 1)
            constant = (x, y)[axis]
        case FromInstruction(point, dx, dy):
            add(name, 1)
            add(point, -1)
            constant = (dx, dy)[axis]
        case BetweenInstruction((a, b)):
            add(name, 2)
            add(a, -1)
            add(b, -1)
            constant = 0

    return coefficients, Fraction(constant)


def solve_axis(equations: list[Equation]) -> dict[str, Fraction]:
    pivots: dict[str, Equation] = {}

    for coefficients, constant in equations:
        row = dict(coefficients)

        for var in [v for v in row if v in pivots]:
            factor = row.pop(var)
            pivot_row, pivot_constant = pivots[var]
            for v, c in pivot_row.items():
                if v != var:
                    row[v] = row.get(v, Fraction(0)) - factor * c
            constant -= factor * pivot_constant

        row = {v: c for v, c in row.items() if c}
        if not row:
            if constant:
                raise ValueError("Instructions are inconsistent")
            continue

        pivot_var = next(iter(row))
        scale = row[pivot_var]
        row = {v: c / scale for v, c in row.items()}
        constant /= scale

        for other_var, (other_row, other_constant) in pivots.items():
            if factor := other_row.get(pivot_var):
                for v, c in row.items():
                    other_row[v] = other_row.get(v, Fraction(0)) - factor * c
                pivots[other_var] = (
                    {v: c for v, c in other_row.items() if c},
                    other_constant - factor * constant,
                )

        pivots[pivot_var] = (row, constant)

    return {var: constant for var, (row, constant) in pivots.items() if len(row) == 1}


def find_point(target: str) -> tuple[int, int]:
    instructions = [parse_line(line) for line in load_data()]

    coords = []
    for axis in (0, 1):
        solved = solve_axis(
            [to_equation(name, ins, axis) for name, ins in instructions]
        )
        if target not in solved:
            raise ValueError(f"{target} cannot be determined from the instructions")
        value = solved[target]
        if value.denominator != 1:
            raise ValueError(f"{target} is not on integer coordinates: {value}")
        coords.append(int(value))

    return coords[0], coords[1]
