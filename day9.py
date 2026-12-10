# reading input
from collections import deque

with open("input.txt") as f:
    puzzle = [list(line.strip()) for line in f]

height = len(puzzle)
width = len(puzzle[0])

# # is an obstruction; no traces can pass through this tile.
# . is a damaged trace. A trace clearly was supposed to be here, but you can't tell what shape it needs to be.
# | is a vertical trace. It connects to the tiles above and below it.
# - is a horizontal trace. It connects to its left and right.
# The last four types of tiles are all corner-shaped traces:
# F connects to the tile below it and the tile to the right.
# 7 connects to the tile below it and the tile to the left.
# L connects to the tile above it and the tile to the right.
# J connects to the tile above it and the tile to the left.
# exactly two directions -> so it works if you either can connect 2 or can block 2 possible paths

left_pass = ["-", "L", "F"]
left_blocked = ["#", "7", "J","|"]
right_pass = ["-", "7", "J"]
right_blocked = ["#", "L", "F","|"]
up_pass = ["|", "F", "7"]
up_blocked = ["#", "L", "J","-"]
down_pass = ["|", "L", "J"]
down_blocked = ["#", "7", "F","-"]


def determine_piece(y, x):
    if puzzle[y][x] != ".":
        return None

    up = y - 1
    down = y + 1
    left = x - 1
    right = x + 1

    # identifying corners
    if up < 0 and left < 0:
        return "F"
    elif up < 0 and right >= width:
        return "7"
    elif down >= height and left < 0:
        return "L"
    elif down >= height and right >= width:
        return "J"

    if left >= 0 and right < width and up >= 0 and down < height:
        if (puzzle[y][left] in left_blocked and puzzle[y][right] in right_blocked) or (
            puzzle[up][x] in up_pass and puzzle[down][x] in down_pass
        ):  # left and right blocked, but up and down can
            return "|"
        elif (puzzle[up][x] in up_blocked and puzzle[down][x] in down_blocked) or (
            puzzle[y][left] in left_pass and puzzle[y][right] in right_pass
        ):  # up and down blocked, but left and right can
            return "-"
        elif (
            puzzle[y][right] in right_blocked and puzzle[down][x] in down_blocked
        ) or (puzzle[y][left] in left_pass and puzzle[up][x] in up_pass):
            # bottom and right blocked, left and top can
            return "J"
        elif (puzzle[y][left] in left_blocked and puzzle[down][x] in down_blocked) or (
            puzzle[y][right] in right_pass and puzzle[up][x] in up_pass
        ):
            # bottom and left blocked, right and top can
            return "L"
        elif (puzzle[y][right] in right_blocked and puzzle[up][x] in up_blocked) or (
            puzzle[y][left] in left_pass and puzzle[down][x] in down_pass
        ):
            # top and right blocked, left and bottom can
            return "7"
        elif (puzzle[y][left] in left_blocked and puzzle[up][x] in up_blocked) or (
            puzzle[y][right] in right_pass and puzzle[down][x] in down_pass
        ):
            # top and left blocked, right and bottom can
            return "F"

    # along edges
    if up < 0 and left >= 0 and right < width:
        # either - or 7 or F
        if (puzzle[y][left] in left_pass and puzzle[y][right] in right_pass) or (
            puzzle[down][x] in down_blocked
        ):
            return "-"
        elif puzzle[y][right] in right_blocked or (puzzle[y][left] in left_pass and puzzle[down][x] in down_pass):
            return "7"
        elif puzzle[y][left] in left_blocked or (puzzle[y][right] in right_pass and puzzle[down][x] in down_pass):
            return "F"

    elif down >= height and left >= 0 and right < width:
        # either - or J or L
        if (puzzle[y][left] in left_pass and puzzle[y][right] in right_pass) or (
            puzzle[up][x] in up_blocked
        ):
            return "-"
        elif puzzle[y][right] in right_blocked or (puzzle[y][left] in left_pass and puzzle[up][x] in up_pass):
            return "J"
        elif puzzle[y][left] in left_blocked or (puzzle[y][right] in right_pass and puzzle[up][x] in up_pass):
            return "L"

    elif left < 0 and up >= 0 and down < height:
        # either | or F or L
        if (puzzle[up][x] in up_pass and puzzle[down][x] in down_pass) or (
             puzzle[y][right] in right_blocked
        ):
            return "|"
        elif puzzle[up][x] in up_blocked or (puzzle[y][right] in right_pass and puzzle[down][x] in down_pass):
            return "F"
        elif puzzle[down][x] in down_blocked or (puzzle[y][right] in right_pass and puzzle[up][x] in up_pass):
            return "L"

    elif right >= width and up >= 0 and down < height:
        # either | or J or 7
        if (puzzle[up][x] in up_pass and puzzle[down][x] in down_pass) or (
            puzzle[y][left] in left_blocked
        ):
            return "|"
        elif puzzle[up][x] in up_blocked or (puzzle[y][left] in left_pass and puzzle[down][x] in down_pass):
            return "7"
        elif puzzle[down][x] in down_blocked or (puzzle[y][left] in left_pass and puzzle[up][x] in up_pass):
            return "J"
    # if directions are sealed off
    # can be every possible option

    return None


def qn_pt1(puzzle):
    queue = deque()
    for y in range(len(puzzle)):
        for x in range(len(puzzle[0])):
            new_piece = determine_piece(y, x)
            if new_piece:
                puzzle[y][x] = new_piece
                queue.append((y, x))

    directions = [
        (0, 1),
        (0, -1),
        (1, 0),
        (-1, 0)]

    while queue:
        y, x = queue.popleft()

        for dy, dx in directions:
            ny, nx = y + dy, x + dx

            if 0 <= ny < height and 0 <= nx < width:
                new_piece = determine_piece(ny, nx)

                if new_piece:
                    puzzle[ny][nx] = new_piece
                    queue.append((ny, nx))

    # | takes 2 microseconds to print.
    # - takes 3 microseconds to print.
    # F takes 5 microseconds to print.
    # 7 takes 7 microseconds to print.
    # L takes 11 microseconds to print.
    # J takes 13 microseconds to print.

    print_time = {
        ".": 0,
        "#": 0,
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13
    }
    result = 0
    
    for y in range(len(puzzle)):
        for x in range(len(puzzle[0])):
            position_factor = (y + 1) + 1000 * x
            actual_time = print_time[puzzle[y][x]] * position_factor
            result += actual_time
    return result

def qn_pt2(puzzle):
    pass


print(qn_pt1(puzzle))
print(qn_pt2(puzzle))

