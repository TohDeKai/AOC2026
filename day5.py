from collections import deque
from itertools import product


def identify_type(button):
    if len(button) == 1:
        return "A"
    elif button[0] == "*":
        return "*A"
    elif button[0] == "/":
        return "/A"
    elif button == "oct" or button == "bksp":
        return button
    else:
        return "A->B"


def press_button(value, button):
    button_type = identify_type(button)

    if button_type == "A":
        if value == "0":
            return button

        return value + button

    elif button_type == "*A":
        return str(int(value) * int(button[1:]))

    elif button_type == "/A":
        return str(int(value) // int(button[1:]))

    elif button_type == "A->B":
        a, b = button.split("->")
        return value.replace(a, b)

    elif button_type == "oct":
        return str(oct(int(value))[2:])

    elif button_type == "bksp":
        return value[:-1] if len(value) > 1 else "0"


def rhythmic_factory_pt1(puzzle):
    buttons = [button[1:-1] for button in puzzle.split(" ")]

    perms = (perm for length in range(1, 4) for perm in product(buttons, repeat=length))
    result = 0

    combinations = set()

    for perm in perms:
        value = "0"

        for button in perm:
            value = press_button(value, button)

        if value not in combinations:
            result += int(value)
            combinations.add(value)

    return result


def rhythmic_factory_pt2(puzzle):
    buttons = [button[1:-1] for button in puzzle.split(" ")]

    visited = {"0"}
    queue = deque(["0"])
    result = 0

    while queue:
        value = queue.popleft()

        for button in buttons:
            new_value = press_button(value, button)

            if len(new_value) > 4:
                continue

            if new_value not in visited:
                visited.add(new_value)
                queue.append(new_value)
                result += int(new_value)

    return result


# reading input
with open("input.txt") as f:
    puzzle = f.readline().strip()

print(rhythmic_factory_pt1(puzzle))
print(rhythmic_factory_pt2(puzzle))
