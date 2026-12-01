from pathlib import Path


def load_data() -> list[int]:
    return [int(x) for x in Path("input_data.txt").read_text().splitlines()]
