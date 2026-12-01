from collections import Counter

from utils import load_data


def main():
    data = load_data()

    count = Counter(data)

    [first, _], [second, _], [third, _] = count.most_common(3)

    print(first * second * third)


if __name__ == "__main__":
    main()
