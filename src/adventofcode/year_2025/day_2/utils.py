from pathlib import Path
from typing import cast


def load_data() -> list[tuple[int, int]]:
    return cast(
        list[tuple[int, int]],
        [tuple(map(int, x.split("-"))) for x in Path("input_data.txt").read_text().split(",")]
    )
