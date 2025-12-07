from utils import load_data


def main():
    data = load_data()
    result = 0

    for x in data:
        ds = ""
        c_index = 0
        for i in range(11, -1, -1):
            j = -i if i != 0 else len(x)
            chunk = x[c_index:j]
            d = max(chunk)
            c_index = chunk.index(d) + c_index + 1
            ds += str(d)
        result += int(ds)

    print(result)


if __name__ == '__main__':
    main()