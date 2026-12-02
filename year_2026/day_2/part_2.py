from collections import Counter

from utils import get_jump_size, get_number_representation, load_data


def main():
    data = load_data()
    data_in_numbers = [get_number_representation(i) for i in data[:-1]]
    data_counter = Counter(data_in_numbers)

    positions_jumped = 0
    last_position = 0

    while len(data_counter) > 0:
        position = max(data_counter, key=lambda x: get_jump_size(last_position, x))

        positions_jumped += get_jump_size(last_position, position)
        positions_jumped += 6 * (data_counter[position] - 1)

        data_counter.pop(position)
        last_position = position

    print(positions_jumped)


if __name__ == "__main__":
    main()
