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


def main():
    data = load_data()

    lines: defaultdict[str, set[str]] = defaultdict(set)
    for id, cons, *_ in (i.split("-") for i in data):
        cons = cons.split(",")
        lines[id].update(cons)
        for con in cons:
            lines[con].add(id)

    corners = [id for id, cons in lines.items() if len(cons) == 2]
    known = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

    corner_directions = {
        "top_left": (1, 1),
        "top_right": (-1, 1),
        "bottom_left": (1, -1),
        "bottom_right": (-1, -1),
    }

    found = {}
    for corner in corners:
        dist = {p: len(shortest_path(lines, p, corner)) for p in known}
        for name, (dx, dy) in corner_directions.items():
            if len({dist[p] - dx * x - dy * y for p, (x, y) in known.items()}) == 1:
                found[name] = corner

    target = "2026"
    known_x, known_y = known["1"]

    edge = shortest_path(lines, found["top_left"], found["top_right"])

    known_edge_point = min(edge, key=lambda p: len(shortest_path(lines, "1", p)))
    edge_y = known_y - (len(shortest_path(lines, "1", known_edge_point)) - 1)

    target_edge_point = min(edge, key=lambda p: len(shortest_path(lines, target, p)))
    target_x = known_x + edge.index(target_edge_point) - edge.index(known_edge_point)

    target_y = edge_y + (len(shortest_path(lines, target_edge_point, target)) - 1)

    print(f"{target_x},{target_y}")


if __name__ == "__main__":
    main()
