from utils import load_data


def main():
    data = load_data()
    result = 0

    for nums, op in data:
        result += op(*nums)

    print(result)


if __name__ == '__main__':
    main()