# reading input
from collections import defaultdict, deque
import re
import numpy as np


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

def find_relative_coord(location, x ,y):
   return (location[0] + x, location[1] + y)

def find_between_coord(location_a, location_b):
    x = (location_a[0] + location_b[0]) // 2
    y = (location_a[1] + location_b[1]) // 2
    return (x,y)

def find_coords(location):
    if location in absolute_coordinates:
        print("FOUND", location, absolute_coordinates[location])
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
                relative_coordinates[current_location] = (int(match.groups()[1]),int(match.groups()[2]),match.groups()[3])
            else:
                between[current_location] = (match.groups()[1],match.groups()[2])
            break

def qn_pt1():

    return find_coords('SHOVEL') 

def qn_pt2():
    return find_coords('X')

# print(qn_pt1())
print(qn_pt2())
