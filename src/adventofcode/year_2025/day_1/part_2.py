from utils import load_data


def main():
    data = load_data()
    current = 50
    result = 0

    for i in data:
        c_sum = current + i
        if c_sum >= 100 or c_sum <= 0:
            result += abs(c_sum) // 100
            if c_sum <= 0 and current != 0:
                result +=1
        current = c_sum % 100

    print(result)


if __name__ == '__main__':
    main()
