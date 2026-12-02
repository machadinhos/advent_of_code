from utils import get_jump_size, get_number_representation, load_data


def main():
    data = load_data()
    data_in_numbers = [get_number_representation(i) for i in data[:-1]]

    positions_jumped = 0
    position = 0
    for i in data_in_numbers:
        positions_jumped += get_jump_size(position, i)
        position = i

    print(positions_jumped)


if __name__ == "__main__":
    main()
