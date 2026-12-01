from pathlib import Path
from itertools import count, combinations_with_replacement
from typing import Generator

def load_data() -> list[tuple[list[bool], list[tuple[int, ...]], list[int]]]:
    lines = [(lights, buttons, x) for lights, *buttons, x in map(lambda line: line.split(), Path("input_data.txt").read_text().splitlines())]
    machines = []
    for lights, buttons, x in lines:
        machines.append((
            list(map(lambda l: l == "#", lights[1:-1])),
            list(map(lambda b: tuple(map(int, b[1:-1].split(','))), buttons)),
            list(map(int, x[1:-1].split(',')))
        ))
    return machines


def get_comb(data: list[tuple[int, ...]], i: int | None = 1) -> Generator[tuple[tuple[int, ...], ...], None, None]:
    for length in count(i):
        for p in combinations_with_replacement(data, length):
            yield p
