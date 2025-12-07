from utils import load_data


def main():
    ranges, _ = load_data()
    result = 0

    ranges = sorted(ranges, key=lambda r: r[0])
    merged = []
    c_start, c_end = ranges[0]

    for start, end in ranges[1:]:
        if start <= c_end:
            c_end = max(c_end, end)
        else:
            merged.append((c_start, c_end))
            c_start, c_end = start, end

    merged.append((c_start, c_end))

    for calc_range in merged:
        start, end = calc_range
        result += end - start + 1

    print(result)


if __name__ == '__main__':
    main()
