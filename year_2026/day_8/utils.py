from math import ceil, isqrt, sqrt
from pathlib import Path


def load_data() -> list[str]:
    return Path("input_data.txt").read_text().splitlines()


def get_steps_needed(start: int, target: int) -> int:
    d = target - start
    if d <= 0:
        return 0
    if isinstance(d, int):
        n = (isqrt(8 * d + 1) - 1) // 2
        return n if n * (n + 1) // 2 >= d else n + 1
    n = ceil((sqrt(8 * d + 1) - 1) / 2)
    return n


def len_after_steps(start: int, steps: int) -> int:
    return start + steps * (steps + 1) // 2


def solve(offset: int = 0) -> str:
    seed, start_str, length_str = [i.split(": ")[1] for i in load_data()]
    start, length = int(start_str), int(length_str)
    start += offset

    steps_needed = get_steps_needed(len(seed), start + length)
    last_step_shift = len_after_steps(len(seed), steps_needed - 1)

    step = 1
    while len(seed) < 2 * steps_needed - 1:
        seed += "".join(reversed(seed[step - 1 : step * 2 - 1]))
        step += 1

    seed = seed[steps_needed - 1 : 2 * steps_needed - 1][::-1]

    return seed[start - last_step_shift - 1 : start - last_step_shift + length - 1]
