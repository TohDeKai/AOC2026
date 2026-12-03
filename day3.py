def foggy_forest_pt1(puzzle):
    """
    let's brute force it

    for each tree, find the possible squares it forms if it's the top left corner

    so it will iterate along it's row, and then check the bottom left and bottom right coords if they are squares, if so, +1
    """
    result = 0
    for y in range(len(puzzle)):
        for x in range(len(puzzle[0])):
            if puzzle[y][x] == "#":
                for i in range(x + 1, len(puzzle[0])):
                    if puzzle[y][i] == "#":
                        side = i - x
                        if (
                            y + side < len(puzzle)
                            and puzzle[y + side][x] == "#"
                            and puzzle[y + side][i] == "#"
                        ):
                            result += 1
    return result


def foggy_forest_pt2(puzzle):
    """
    concept still holds, basically i take each coord and look for its top right corner and then check
     (y,x)
     (1,0)
              (4,1) y_vector = 3, x_vector = 1


    (0,3)
             (3,4)
    """
    result = 0
    width = len(puzzle[0])
    height = len(puzzle)
    for y in range(len(puzzle)):
        for x in range(len(puzzle[0])):
            if puzzle[y][x] == "#":
                for i in range(x + 1, len(puzzle[0])):
                    for j in range(y, len(puzzle)):
                        if puzzle[j][i] == "#":
                            y_vector = j - y
                            x_vector = i - x

                            # bottom right
                            bot_right_x = i + y_vector
                            bot_right_y = j - x_vector

                            # bottom left
                            bot_left_x = x + y_vector
                            bot_left_y = y - x_vector

                            # check if inbounds
                            if (  # noqa: SIM102
                                0 <= bot_left_x < width
                                and 0 <= bot_right_x < width
                                and 0 <= bot_left_y < height
                                and 0 <= bot_right_y < height
                            ):
                                if (
                                    puzzle[bot_right_y][bot_right_x] == "#"
                                    and puzzle[bot_left_y][bot_left_x] == "#"
                                ):
                                    result += 1

    return result


# reading input
with open("input.txt") as f:
    puzzle = [line.strip() for line in f]

print(foggy_forest_pt1(puzzle))
print(foggy_forest_pt2(puzzle))
