from itertools import combinations
from utils import load_data, get_area


def main():
    data = load_data()
    max_area = max(
        map(get_area, combinations(data, 2)))
    print(max_area)


if __name__ == '__main__':
    main()
