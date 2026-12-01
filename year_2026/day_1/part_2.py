from collections import Counter

from utils import load_data


def main():
    data = load_data()

    count = Counter(data)

    [first, _], [second, _], [third, _], *_ = sorted(count.items(), key=lambda x: x[1])

    print(first * second * third)


if __name__ == "__main__":
    main()
