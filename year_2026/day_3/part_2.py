from itertools import combinations
from math import comb

from utils import load_data


def main():
    data = load_data()
    trees = {
        (x, y)
        for y, row in enumerate(data)
        for x, cell in enumerate(row)
        if cell == "#"
    }

    squares = 0
    for (x1, y1), (x2, y2) in combinations(trees, 2):
        dx, dy = x2 - x1, y2 - y1
        if (x1 - dy, y1 + dx) in trees and (x2 - dy, y2 + dx) in trees:
            squares += 1
        if (x1 + dy, y1 - dx) in trees and (x2 + dy, y2 - dx) in trees:
            squares += 1

    print(squares // 4)


if __name__ == "__main__":
    main()
