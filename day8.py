# reading input
with open("input.txt") as f:
    puzzle = [line.strip() for line in f]
def qn_pt1(puzzle):
    """
    Generate the password by using 2 pointers
    """
    password_start = int(puzzle[1].replace("Password start: ",""))
    password_length = int(puzzle[2].replace("Password length: ",""))
    generated_password =  [''] * 2000 
    seed = puzzle[0].replace("Seed: ","")
    for i, character in enumerate(seed):
        generated_password[i] = character
    
    l, r = 0, len(seed)
    extension = 0

    while r + extension < 2000: # cant figure out whats the limit so will use a temp number here
        right_counter = 0
        while right_counter <= extension:
            generated_password[r + right_counter] = generated_password[l + extension - right_counter]
            right_counter += 1
        l += 1
        r += right_counter
        extension += 1

    return "".join(generated_password[password_start-1:password_start+password_length-1])

def qn_pt2(puzzle): 
    pass


print(qn_pt1(puzzle))
print(qn_pt2(puzzle))
