from utils import load_data
from collections import defaultdict
from typing import Generator
from math import comb
from itertools import combinations


def compositions(t: int, p: int) -> Generator[tuple[int, ...]]:
    if p <= 0:
        return

    for bars in combinations(range(t + p - 1), p - 1):
        bounds = (-1,) + bars + (t + p - 1,)

        yield tuple(bounds[i + 1] - bounds[i] - 1 for i in range(p))


def count_compositions(t: int, p: int) -> int:
    if p <= 0:
        return 0
    return comb(t + p - 1, p - 1)

def main():
    data = load_data()
    result = 0

    js_bts = [defaultdict(list) for _ in range(len(data))]

    for mi, m in enumerate(data):
        for b in m[1]:
            for bi in b:
                js_bts[mi][bi].append(b)

    sorted_js_bts: tuple[list[tuple[int, list[int]]], ...] = tuple(map(lambda x: list(x.items()), js_bts))

    for m, md in zip(sorted_js_bts, data):
        m.sort(key=lambda x: count_compositions(md[2][x[0]], len(x[1])), reverse=True)

    for (_, bts, js), js_bt in zip(data, sorted_js_bts):
        bts_presses: dict[tuple[int, ...], set[int]] = {}
        i, possible_bts = 0, js_bt.pop()[1]
        while len(js_bt) > 0:
            target = js[i]
            comb_values = defaultdict(set)
            for comp in compositions(target, len(possible_bts)):
                for value, bt in zip(comp, possible_bts):
                    comb_values[bt].add(value)

            for c_b, c_s in comb_values.items():
                bts_presses[c_b] = bts_presses[c_b] & c_s if c_b in bts_presses else c_s

            i += 1
            possible_bts = js_bt.pop()[1]

        print(bts_presses)
        print(js)

    print(result)


if __name__ == '__main__':
    main()
