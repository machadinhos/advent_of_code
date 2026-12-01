from html.parser import endtagfind
from itertools import combinations
from utils import load_data
from math import dist


def main():
    data = load_data()
    combs = combinations(data * 20, 2)
    circuits: list[set[tuple[int,int,int]]] = []

    for b1, b2 in sorted(combs, key=lambda b: dist(b[0], b[1])):
        c1 = None
        c2 = None
        for c in circuits:
            if b1 in c:
                c1 = c
                if c2 is not None:
                    break
            if b2 in c:
                c2 = c
                if c1 is not None:
                    break

        if c1 is None and c2 is None:
            circuits.append({b1, b2})
        elif c1 is not None and c2 is None:
            c1.add(b2)
        elif c2 is not None and c1 is None:
            c2.add(b1)
        else:
            circuits.remove(c1)
            if c1 is not c2:
                circuits.remove(c2)
            circuits.append(c1 | c2)

        if len(circuits) == 1 and len(circuits[0]) == len(data):
            print(b1[0] * b2[0])
            return


if __name__ == '__main__':
    main()
