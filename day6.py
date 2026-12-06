from collections import deque
from math import isqrt

import numpy as np

# reading input
with open("input.txt") as f:
    puzzle = [line.strip() for line in f]

connections = {}

for connection in puzzle:
    light, neighbours = connection.split("-")
    neighbours = neighbours.split(",")

    if light not in connections:
        connections[light] = set()

    for neighbour in neighbours:
        connections[light].add(neighbour)
        if neighbour not in connections:
            connections[neighbour] = set()
        connections[neighbour].add(light)


def qn_pt1(puzzle):
    """
    for each light, i am going to BFS to get to all other lights
    light with shortest BFS distance is center
    """

    shortest = float("inf")

    result = None

    for start in connections:
        queue = deque([(start, 0)])
        visited = {start}
        max_distance = 0

        while queue:
            current, dist = queue.popleft()

            max_distance = max(max_distance, dist)

            for neighbour in connections[current]:
                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append((neighbour, dist + 1))

        if max_distance < shortest:
            shortest = max_distance
            result = start

    return result


def find_corners(connections):
    return [light for light, neighbours in connections.items() if len(neighbours) == 2]


def unvisited(edges, node, visited):
    return [edge for edge in edges[node] if edge not in visited]


def trace_perimeter(edges, corner, first, visited):
    """
    walk the outer layer starting from the corner, returning nodes in order.
    """
    ring = [corner, first]
    while True:
        options = [
            edge
            for edge in unvisited(edges, ring[-1], visited)
            if edge not in ring and len(unvisited(edges, edge, visited)) <= 3
        ]
        if not options:
            return ring
        ring.append(options[0])


def perimeter_coords(ring, layer, side):
    directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    x, y = layer, layer
    coords = {}
    for k, node in enumerate(ring):
        coords[node] = (x, y)
        dx, dy = directions[k // side]
        x, y = x + dx, y + dy
    return coords


def next_corner(edges, ring, visited):
    """Inner corner = unvisited common neighbour of the nodes either side of the old corner."""
    corner = (
        set(unvisited(edges, ring[1], visited))
        & set(unvisited(edges, ring[-1], visited))
    ).pop()
    first = next(
        (edge for edge in unvisited(edges, ring[2], visited) if edge in edges[corner]),
        None,
    )
    return corner, first


def grid_coordinates(edges, corner):
    n = isqrt(len(edges))
    if n == 1:
        return {next(iter(edges)): (0, 0)}

    first = next(iter(edges[corner]))
    visited, coords = set(), {}

    for layer in range(n // 2):
        ring = trace_perimeter(edges, corner, first, visited)
        coords.update(perimeter_coords(ring, layer, n - 1 - 2 * layer))
        visited.update(ring)
        if len(visited) < len(edges):
            corner, first = next_corner(edges, ring, visited)

    if n % 2:  # odd grid: single centre node left over
        coords[corner] = (n // 2, n // 2)
    return coords


# The light with ID 1 goes at coordinates 47,30.
# The light with ID 2 goes at coordinates 29,59.
# The light with ID 3 goes at coordinates 56,35.
def qn_pt2(puzzle):
    corners = find_corners(connections)
    grid = grid_coordinates(connections, corners[0])

    real_1 = (47, 30)
    real_2 = (29, 59)
    real_3 = (56, 35)

    relative = np.array([[*grid["1"], 1], [*grid["2"], 1], [*grid["3"], 1]])
    real = np.array([real_1, real_2, real_3])

    transform = np.linalg.solve(relative, real)
    x, y = np.array([*grid["2026"], 1]) @ transform
    print(f"{round(x)},{round(y)}")


print(qn_pt1(puzzle))
print(qn_pt2(puzzle))
