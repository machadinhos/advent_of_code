from pathlib import Path
from itertools import combinations
from typing import cast


def load_data() -> tuple[tuple[int, int, int], ...]:
    return tuple(
        cast(tuple[int, int, int], tuple(map(int, line.split(','))))
        for line in Path("input_data.txt").read_text().splitlines()
    )
