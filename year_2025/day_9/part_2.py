from itertools import combinations
from utils import load_data, get_area


def get_lines(ps:  list[tuple[int, int]]) -> list[tuple[tuple[int, int], tuple[int, int]]]:
    lines = []
    for i, p in enumerate(ps[:-1]):
        lines.append((p, ps[i + 1]))
    lines.append((ps[-1], ps[0]))
    return lines


def check_if_crosses_rect(ps, ls):
    x_min, x_max = sorted([p[0] for p in ps])
    y_min, y_max = sorted([p[1] for p in ps])

    (lx1, ly1), (lx2, ly2) = ls
    dx, dy = lx2 - lx1, ly2 - ly1

    if (x_min <= lx1 <= x_max and y_min <= ly1 <= y_max) and \
            (x_min <= lx2 <= x_max and y_min <= ly2 <= y_max):
        mid_x, mid_y = (lx1 + lx2) / 2, (ly1 + ly2) / 2
        return (x_min < mid_x < x_max) and (y_min < mid_y < y_max)

    if dx != 0:
        t = (x_min - lx1) / dx
        y_hit = ly1 + t * dy
        if 0 < t < 1 and y_min < y_hit < y_max: return True

        t = (x_max - lx1) / dx
        y_hit = ly1 + t * dy
        if 0 < t < 1 and y_min < y_hit < y_max: return True

    if dy != 0:
        t = (y_min - ly1) / dy
        x_hit = lx1 + t * dx
        if 0 < t < 1 and x_min < x_hit < x_max: return True

        t = (y_max - ly1) / dy
        x_hit = lx1 + t * dx
        if 0 < t < 1 and x_min < x_hit < x_max: return True

    return False


def main():
    data = load_data()
    lines = get_lines(data)
    max_area = 0

    for ps in combinations(data, 2):
        for ls in lines:
            if check_if_crosses_rect(ps, ls):
                break
        else:
            max_area = max(max_area, get_area(ps))

    print(max_area)


if __name__ == '__main__':
    main()
