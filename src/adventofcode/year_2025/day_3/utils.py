from pathlib import Path


def load_data() -> list[list[int]]:
    return [list(map(int, list(x))) for x in Path("input_data.txt").read_text().splitlines()]
