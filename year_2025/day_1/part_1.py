from utils import load_data


def main():
    data = load_data()
    current = 50
    result = 0

    for i in data:
        current = (current + i) % 100
        if current == 0:
            result += 1
    print(result)


if __name__ == '__main__':
    main()