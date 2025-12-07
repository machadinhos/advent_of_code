from utils import load_data, Slot
from functools import lru_cache


def main():
    data = load_data()

    @lru_cache(maxsize=None)
    def count_paths(start_col: int, start_row: int) -> int:
        result = 0
        if start_row == len(data) - 1:
            return 1

        if data[start_row + 1][start_col] == Slot.SPLITTER:
            result += count_paths(start_col + 1, start_row + 1)
            result += count_paths(start_col - 1, start_row + 1)
        else:
            result += count_paths(start_col, start_row + 1)

        return result

    print(count_paths(data[0].index(Slot.BEAM), 0))


if __name__ == '__main__':
    main()