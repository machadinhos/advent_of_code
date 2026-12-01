from utils import load_data, Slot


def main():
    data = load_data()
    result = 0

    for x, line in enumerate(data[:-1]):
        next_line = data[x + 1]
        for y, point in enumerate(line):
            if point != Slot.BEAM:
                continue
            if next_line[y] == Slot.SPLITTER:
                next_line[y + 1], next_line[y - 1] = Slot.BEAM, Slot.BEAM
                result += 1
            else:
                next_line[y] = Slot.BEAM

    print(result)


if __name__ == '__main__':
    main()
