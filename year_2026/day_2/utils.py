from pathlib import Path


def load_data() -> str:
    return Path("input_data.txt").read_text()


def get_number_representation(i: str) -> int:
    if i == "r":
        return 0
    elif i == "o":
        return 1
    elif i == "y":
        return 2
    elif i == "g":
        return 3
    elif i == "b":
        return 4
    elif i == "v":
        return 5
    else:
        raise ValueError(f"Invalid input: {i}")


def get_jump_size(start: int, end: int) -> int:
    if start == end:
        return 6
    elif start < end:
        return end - start
    else:
        return 6 - (start - end)
