from utils import load_data


def main():
    data = load_data()
    result = 0

    for x in data:
        d1 = max(x[:-1])
        d1_index = x.index(d1)
        d2 = max(x[d1_index + 1:])
        result += int(f"{d1}{d2}")

    print(result)


if __name__ == '__main__':
    main()