from utils import load_data


def safe_get(i, lst: list[int]) -> int | None:
    return lst[i] if 0 <= i < len(lst) else None


def main():
    data = load_data()
    has_removed_any = True
    result = 0
    while has_removed_any:
        has_removed_any = False
        for row, x in enumerate(data):
            for col, y in enumerate(x):
                if not y:
                    continue
                ad = 0
                top_row = data[row - 1] if row > 0 else None
                mid_row = data[row]
                bottom_row = data[row + 1] if row < len(data) - 1 else None
                if top_row is not None:
                    ad += 1 if safe_get(col - 1, top_row) else 0
                    ad += 1 if top_row[col] else 0
                    ad += 1 if safe_get(col + 1, top_row) else 0
                if mid_row is not None:
                    ad += 1 if safe_get(col - 1, mid_row) else 0
                    ad += 1 if safe_get(col + 1, mid_row) else 0
                if bottom_row is not None:
                    ad += 1 if safe_get(col - 1, bottom_row) else 0
                    ad += 1 if bottom_row[col] else 0
                    ad += 1 if safe_get(col + 1, bottom_row) else 0

                if ad < 4:
                    has_removed_any = True
                    data[row][col] = False
                    result += 1

    print(result)


if __name__ == '__main__':
    main()