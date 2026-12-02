from collections import defaultdict

sequence = ['r','o','y','g','b','v']
SEQUENCE_LENGTH = len(sequence)

def find_next(curr, next_char):
    """
    It will take the current pointer within the sequence and next character in sequence;
    It will move the pointer until it reaches the next character and return the distance travelled
    It will also go back to the start once it's the end of the current sequence
    It will return (current pointer, distance travelled)
    """
    dist = 0
    while dist <= SEQUENCE_LENGTH:
        if sequence[curr] == next_char and dist != 0:
            return (dist, curr)
        if curr == SEQUENCE_LENGTH - 1:
            curr -= SEQUENCE_LENGTH
        curr += 1
        dist += 1
    return None

def fulminating_farmland_pt1(puzzle):
    pointer, n = 0, len(puzzle)
    pointer_in_sequence = 0
    result = 0
    while pointer < n:
        find_next_tuple = find_next(pointer_in_sequence, puzzle[pointer])
        pointer_in_sequence = find_next_tuple[1]
        result += find_next_tuple[0]
        pointer += 1
    return result

def fulminating_farmland_pt2(puzzle):
    count = defaultdict(int)
    for char in puzzle:
        count[char] += 1
        
    sorted_sequence = 'r' * count['r'] 
    for i in sequence[-1:0:-1]:
        print(i)
        sorted_sequence += i * count[i] 

    return(fulminating_farmland_pt1(sorted_sequence))

# reading input
with open("input.txt") as f:
    puzzle = f.readlines()[0]


print(fulminating_farmland_pt1(puzzle))
print(fulminating_farmland_pt2(puzzle))
