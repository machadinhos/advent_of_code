from pathlib import Path
from enum import Enum, auto

class Slot(Enum):
    EMPTY = auto()
    BEAM = auto()
    SPLITTER = auto()

def get_slot(c: str) -> Slot:
    if c == "S":
        return Slot.BEAM
    elif c == ".":
        return Slot.EMPTY
    elif c == "^":
        return Slot.SPLITTER
    else:
        raise Exception("No slot match")

def load_data() -> list[list[Slot]]:
    data = [list(line) for line in Path("input_data.txt").read_text().splitlines()]
    return [list(map(get_slot, l)) for l in data]
