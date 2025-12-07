from pathlib import Path


def load_data() -> tuple[list[tuple[int, ...]], tuple[int, ...]]:
    ranges, ids = Path("input_data.txt").read_text().split("\n\n")
    ranges = [x.split("-") for x in ranges.splitlines()]
    ranges = [tuple(map(int, x)) for x in ranges]
    ids = tuple(map(int, ids.splitlines()))
    return ranges, ids
