from utils import load_data
from typing import Generator


def chunk_str(s: str) -> Generator[str, None, None]:
    s_len = len(s)
    for i in range(len(s) // 2):
        c = s[:i + 1]
        if s_len % len(c) == 0:
            yield c


def main():
    data = load_data()
    result = 0

    for l, r in data:
        for i in range(l, r + 1):
            i_str = str(i)
            str_len = len(i_str)
            if str_len == 1:
                continue
            for chunk in chunk_str(i_str):
                if chunk * (str_len // len(chunk)) == i_str:
                    result += i
                    break

    print(result)


if __name__ == '__main__':
    main()
