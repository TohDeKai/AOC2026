from collections import deque


def qn_pt1(puzzle):
    """
    for each light, i am going to BFS to get to all other lights
    light with shortest BFS distance is center
    """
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


def qn_pt2(puzzle):
    pass


# reading input
with open("input.txt") as f:
    puzzle = [line.strip() for line in f]

print(qn_pt1(puzzle))
print(qn_pt2(puzzle))
