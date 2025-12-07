from utils import load_data, get_result


def add_10000000000000_to_prize_pos(
    machines: list[((int, int), (int, int), (int, int))],
) -> list[((int, int), (int, int), (int, int))]:
    new_machines = []
    for button_a, button_b, (prize_x, prize_y) in machines:
        new_machines.append((button_a, button_b, (prize_x + 10000000000000, prize_y + 10000000000000)))
    return new_machines


def main():
    input_data = load_data()
    input_data = add_10000000000000_to_prize_pos(input_data)

    print(get_result(input_data))


if __name__ == "__main__":
    main()
