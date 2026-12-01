from pathlib import Path
from typing import cast


def load_data() -> list[tuple[int, int]]:
    return list(
        cast(tuple[int, int], tuple(map(int, line.split(','))))
        for line in Path("input_data.txt").read_text().splitlines()
    )


def get_area(ps: tuple[tuple[int, int], tuple[int, int]]) -> int:
    return (abs(ps[0][0] - ps[1][0]) + 1) * (abs(ps[0][1] - ps[1][1]) + 1)