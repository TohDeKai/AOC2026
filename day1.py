from collections import defaultdict


def dusty_shed_pt1(puzzle):
    count = defaultdict(int)
    for id in puzzle:
        id = id.strip()
        count[id] += 1

    sorted_count = sorted(count.items(), key=lambda item: item[1], reverse=True)
    top_3 = sorted_count[:3]

    result = 1

    for tuple in top_3:
        result *= int(tuple[0])

    return result


def dusty_shed_pt2(puzzle):
    count = defaultdict(int)
    for id in puzzle:
        id = id.strip()
        count[id] += 1

    sorted_count = sorted(count.items(), key=lambda item: item[1])
    top_3 = sorted_count[:3]

    result = 1

    for tuple in top_3:
        result *= int(tuple[0])

    return result


# reading input
with open("input.txt") as f:
    puzzle = f.readlines()

print(dusty_shed_pt2(puzzle))
