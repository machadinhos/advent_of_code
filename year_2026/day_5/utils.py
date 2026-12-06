from pathlib import Path


def load_data() -> list[str]:
    return Path("input_data.txt").read_text()[1:-2].split("] [")
