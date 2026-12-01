from pathlib import Path


def load_data() -> list[list[bool]]:
    return [list(map(lambda i: i == "@", x)) for x in Path("input_data.txt").read_text().splitlines()]
