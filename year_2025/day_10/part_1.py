from utils import load_data, get_comb


def main():
    data = load_data()
    result = 0

    for machine in data:
        for comb in get_comb(machine[1]):
            current_state = [False for _ in machine[0]]
            for button in comb:
                for b_i in button:
                    current_state[b_i] = not current_state[b_i]
            if current_state == machine[0]:
                result += len(comb)
                break

    print(result)


if __name__ == '__main__':
    main()
