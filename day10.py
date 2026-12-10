from collections import deque

# reading input
with open("input.txt", "r") as f:
    puzzle = f.read()
    puzzle = [block.strip().splitlines() for block in puzzle.strip().split("\n\n")]


def find_nearest_s(grid, x, y):
    rows = len(grid)
    cols = len(grid[0])

    queue = deque([(x, y, 0)])
    visited = {(x, y)}

    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    while queue:
        x, y, steps = queue.popleft()

        if grid[y][x] == "S":
            return (x, y), steps

        for dx, dy in directions:
            nx, ny = x + dx, y + dy

            if not (0 <= nx < cols and 0 <= ny < rows):
                continue

            if grid[ny][nx] == "#" or (nx, ny) in visited:
                continue

            visited.add((nx, ny))
            queue.append((nx, ny, steps + 1))

    return None, -1


def solve(input_text):
    results = []

    for grid in input_text:
        grid_results = []

        for y, row in enumerate(grid):
            for x, cell in enumerate(row):
                if cell == "@":
                    nearest_s, steps = find_nearest_s(grid, x, y)
                    grid_results.append(
                        {"start": (x, y), "nearest_s": nearest_s, "steps": steps}
                    )

        results.append(grid_results)

    return results


def qn_pt1(puzzle):
    """
    for each region,
        for each robot,
            BFS until you find an unoccupied S
    """
    results = solve(puzzle)
    multiplied = 1
    for i, grid_results in enumerate(results):
        min_instrutions = 0
        for result in grid_results:
            min_instrutions += result["steps"]
        multiplied *= min_instrutions
    return multiplied


def qn_pt2(puzzle):
    pass


print(qn_pt1(puzzle))
print(qn_pt2(puzzle))
