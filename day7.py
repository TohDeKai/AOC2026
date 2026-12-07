from collections import defaultdict, deque
import re
from sympy import symbols, Eq, solve

# reading input
with open("input.txt") as f:
    puzzle = [line.strip() for line in f]

patterns = {
    "absolute_position": r"^([A-Z]+) is at (-?\d+),(-?\d+)$",

    "relative_position": r"^([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)$",

    "between": r"^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$",
}

absolute_coordinates = defaultdict(list)
relative_coordinates = defaultdict(list)
between = defaultdict(list)

def find_relative_coord(location, x, y, reverse=False):
    if reverse:
        return (location[0] - x, location[1] - y)

    return (location[0] + x, location[1] + y)

def find_between_coord(location_a, location_b):
    x = (location_a[0] + location_b[0]) // 2
    y = (location_a[1] + location_b[1]) // 2
    return (x,y)

def find_coords(location):
    if location in absolute_coordinates:
        return absolute_coordinates[location]
    elif location in relative_coordinates:
        other_location = relative_coordinates[location][2]
        return find_relative_coord(find_coords(other_location),relative_coordinates[location][0],relative_coordinates[location][1])
    elif location in between:
        return find_between_coord(find_coords(between[location][0]),find_coords(between[location][1]))
    else:
        print("can't find") # does this exist?

for coordinates in puzzle:
    for category, pattern in patterns.items():
        match = re.match(pattern, coordinates)

        if match:
            current_location = match.groups()[0]
            if category == "absolute_position":
                absolute_coordinates[current_location] = (int(match.groups()[1]),int(match.groups()[2]))
            elif category == "relative_position":
                relative_coordinates[current_location].append((int(match.groups()[1]),int(match.groups()[2]),match.groups()[3]))
            else:
                between[current_location].append((match.groups()[1],match.groups()[2]))
            break

def qn_pt1():

    return find_coords('SHOVEL') 

def qn_pt2():
    locations = set(absolute_coordinates)

    for location, rules in relative_coordinates.items():
        locations.add(location)
        for dx, dy, other in rules:
            locations.add(other)

    for midpoint, rules in between.items():
        locations.add(midpoint)
        for a, b in rules:
            locations.add(a)
            locations.add(b)

    # Each location has an x and y variable.
    coords = {}

    for location in locations:
        x, y = symbols(f"x_{location} y_{location}")
        coords[location] = (x, y)

    equations = []

    # Absolute positions
    for location, (x, y) in absolute_coordinates.items():
        equations.append(Eq(coords[location][0], x))
        equations.append(Eq(coords[location][1], y))

    # Relative positions
    for location, rules in relative_coordinates.items():
        x1, y1 = coords[location]

        for dx, dy, other in rules:
            x2, y2 = coords[other]

            equations.append(Eq(x1, x2 + dx))
            equations.append(Eq(y1, y2 + dy))

    # Between relationships
    for midpoint, rules in between.items():
        mx, my = coords[midpoint]

        for a, b in rules:
            ax, ay = coords[a]
            bx, by = coords[b]

            equations.append(Eq(2 * mx, ax + bx))
            equations.append(Eq(2 * my, ay + by))

    variables = [
        variable
        for pair in coords.values()
        for variable in pair
    ]

    solution = solve(
        equations,
        variables,
        dict=True
    )

    result = solution[0]
    find_this = "X"
    print(find_this, result.get(coords[find_this][0]), result.get(coords[find_this][1]))

print(qn_pt1())
print(qn_pt2())

