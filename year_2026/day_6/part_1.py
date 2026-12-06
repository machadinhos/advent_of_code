from collections import defaultdict, deque
from collections.abc import Iterator

from utils import load_data


def bfs(graph: dict[str, set[str]], start: str) -> Iterator[tuple[str, str, int]]:
    seen = {start}
    queue = deque([(start, 0)])
    yield start, start, 0

    while queue:
        current, moves = queue.popleft()
        for neighbor in graph.get(current, set()):
            if neighbor in seen:
                continue
            seen.add(neighbor)
            yield neighbor, current, moves + 1
            queue.append((neighbor, moves + 1))


def shortest_path(graph: dict[str, set[str]], start: str, end: str) -> list[str]:
    came_from: dict[str, str] = {}

    for point, parent, _ in bfs(graph, start):
        came_from[point] = parent
        if point == end:
            path = []
            step = point
            while step != start:
                path.append(step)
                step = came_from[step]
            return path[::-1]

    raise ValueError(f"No path from {start!r} to {end!r}")


def reachable_within(
    graph: dict[str, set[str]], start: str, max_moves: int
) -> set[str]:
    reachable: set[str] = set()

    for point, _, moves in bfs(graph, start):
        if moves > max_moves:
            break
        reachable.add(point)

    return reachable


def main():
    data = load_data()

    lines: defaultdict[str, set[str]] = defaultdict(set)
    for id, cons, *_ in (i.split("-") for i in data):
        cons = cons.split(",")
        lines[id].update(cons)
        for con in cons:
            lines[con].add(id)

    corners = [id for id, cons in lines.items() if len(cons) == 2]
    side_a, side_b, diagonal = sorted(
        (shortest_path(lines, corners[0], corner) for corner in corners[1:]), key=len
    )

    side_a_mid = side_a[len(side_a) // 2 - 1]
    opposite_side = shortest_path(lines, side_b[-1], diagonal[-1])
    opposite_side_mid = opposite_side[len(opposite_side) // 2 - 1]

    half_side = len(side_a) // 2
    print(
        next(
            iter(
                reachable_within(lines, side_a_mid, half_side).intersection(
                    reachable_within(lines, opposite_side_mid, half_side)
                )
            )
        )
    )


if __name__ == "__main__":
    main()
