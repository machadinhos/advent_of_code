from pathlib import Path


def load_data() -> list[int]:
    return [-int(x[1:]) if x[0] == "L" else int(x[1:]) for x in Path("input_data.txt").read_text().splitlines()]
