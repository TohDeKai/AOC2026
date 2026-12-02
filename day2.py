from collections import Counter

SEQUENCE = ['r','o','y','g','b','v']
SEQUENCE_LENGTH = len(SEQUENCE)

def find_next(current_index, target):
    """Return the distance and new index to reach target."""
    target_index = SEQUENCE.index(target)

    distance = (target_index - current_index) % SEQUENCE_LENGTH

    if distance == 0:
        distance += SEQUENCE_LENGTH

    return distance, target_index


def fulminating_farmland_pt1(puzzle):
    total_distance = current_index =  0

    for char in puzzle:
        distance, current_index = find_next(current_index, char)
        total_distance += distance

    return total_distance

def fulminating_farmland_pt2(puzzle):
    count = Counter(puzzle)

    sorted_sequence = 'r' * count['r'] 
    for i in reversed(SEQUENCE[1:]):
        sorted_sequence += i * count[i] 

    return(fulminating_farmland_pt1(sorted_sequence))

# reading input
with open("input.txt") as f:
    puzzle = f.readline().strip()

print(fulminating_farmland_pt1(puzzle))
print(fulminating_farmland_pt2(puzzle))
