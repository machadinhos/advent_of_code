from pathlib import Path
import re
from typing import Callable

def add(*args: int) -> int:
    return sum(args)

def mul(*args: int) -> int:
    c = 1
    for n in args:
        c *= n
    return c

def load_data() -> list[tuple[tuple[int, int, int, int], Callable[[int, ...], int]]]:
    data = Path("input_data.txt").read_text().splitlines()
    data = [re.sub(r"\s+", " ", x).split(" ") for x in data]
    final_data = []
    for i in range(len(data[0])):
        n1, n2, n3, n4, op = int(data[0][i]), int(data[1][i]), int(data[2][i]), int(data[3][i]), data[4][i]
        final_data.append(((n1, n2, n3, n4), mul if op == "*" else add))
    print(len(final_data))
    return final_data

def load_data2() -> list[tuple[list[int], Callable[[int, ...], int]]]:
    data = Path("input_data.txt").read_text().splitlines()
    operations = re.sub(r"\s+", " ", data[-1]).split(" ")
    operations = list(map(lambda o: mul if o == "*" else add, operations))
    data[4] = " " + data[4][1:]
    nums = []
    c_nums = []
    for i in range(len(data[0])):
        if data[4][i] != " ":
            nums.append(c_nums)
            c_nums = []
        num = ""
        for j in range(4):
            num += data[j][i] if data[j][i] != " " else ""
        if num != "":
            c_nums.append(int(num))

    nums.append(c_nums)

    return [(nums[i], operations[i]) for i in range(len(nums))]