from utils import load_data


def main():
    data = load_data()

    instructions = 0
    for line in data:
        line_chars = set(line.replace("?", ""))

        if len(line_chars) == 0 or len(line_chars) == 1:
            instructions += 1
            continue

        for i in range(len(line_chars), len(line) + 1):
            if all(len(set(line[s::i].replace("?", ""))) <= 1 for s in range(i)):
                instructions += i
                break

    print(instructions)


if __name__ == "__main__":
    main()
