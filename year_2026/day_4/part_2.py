from utils import load_data


def main():
    data = load_data()
    line = "".join(data)
    line_chars = set(line.replace("?", ""))

    if len(line_chars) == 0 or len(line_chars) == 1:
        print(1)
        return

    for i in range(len(line_chars), len(line) + 1):
        if all(len(set(line[s::i].replace("?", ""))) <= 1 for s in range(i)):
            print(i)
            return


if __name__ == "__main__":
    main()
