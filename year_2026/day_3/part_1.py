from utils import load_data


def main():
    data = load_data()

    x1, y1, x2, y2 = 0, 0, 1, 1
    squares = 0
    while y1 < len(data) - 1:
        while x2 < len(data[0]) and y2 < len(data):
            if (
                data[y1][x1] == "#"
                and data[y1][x2] == "#"
                and data[y2][x1] == "#"
                and data[y2][x2] == "#"
                and x2 - x1 == y2 - y1
            ):
                squares += 1
            if x2 < len(data[0]) - 1:
                x2 += 1
            else:
                x2 = x1 + 1
                y2 += 1

        if x1 < len(data[0]) - 1:
            x1 += 1
            x2 = x1 + 1
            y2 = y1 + 1
        else:
            x1, x2 = 0, 1
            y1 += 1
            y2 = y1 + 1

    print(squares)


if __name__ == "__main__":
    main()
