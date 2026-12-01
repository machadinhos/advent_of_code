from utils import load_data2


def main():
    data = load_data2()
    result = 0

    for nums, op in data:
        result += op(*nums)

    print(result)


if __name__ == '__main__':
    main()