from utils import load_data


def main():
    ranges, ids = load_data()
    result = 0

    for id in ids:
        for start, end in ranges:
            if start <= id <= end:
                result += 1
                break

    print(result)


if __name__ == '__main__':
    main()