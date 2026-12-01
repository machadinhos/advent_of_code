from utils import load_data


def main():
    data = load_data()
    result = 0

    for l, r in data:
        for i in range(l, r + 1):
            i_str = str(i)
            if len(i_str) % 2 != 0:
                continue
            mid_point = len(i_str) // 2
            l_str, r_str = i_str[:mid_point], i_str[mid_point:]
            if l_str == r_str:
                result += i

    print(result)


if __name__ == '__main__':
    main()