# reading input
import math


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


def get_character_at_index(idx, seed):
    """
    character at idx -> original position + some mathematical function
    idx         5    6.   7     8    9     10
    position    0(a) 2(b) 1(b)  5(e) 4(d)  3(c)

    every character is generated from a block of letters
    we want to find which character it is generated from originally (the seed)
    have to work backwards
    starting position of every block
    5 6 8 11
     ^ +1 +2 +3

    can use AP
    an = a + (n - 1)d -> d is 1, a = 0
    Sn = n(n+1) / 2

    what is n in this case then? the number of extensions

    i can identify which iteration (sequence) a character is from using this

    with that, i can count it is the ? idx of that particular sequence -> refer to as offset (diff btwn idx and start of block)

    i will keep doing this backwards until that block is my original seed
    """
    #  seed = 5 + n(n+1) / 2 - solve using quad equation
    
    a = len(seed)
    while idx >= len(seed):
        n = (-1 + math.isqrt(int(1 + 8 * (idx - a)))) // 2
        offset = idx - (len(seed) + (n * (n + 1) / 2))

        idx = 2 * n - offset

    return seed[int(idx)]


def qn_pt2(puzzle):
    """
    abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc
    """
    password_start = int(puzzle[1].replace("Password start: ","")) + 100000000000000
    password_length = int(puzzle[2].replace("Password length: ","")) 
    seed = puzzle[0].replace("Seed: ","")
    result = ""
    for i in range(password_start-1, password_start + password_length-1):
        result += get_character_at_index(i,seed)
    return result

print(qn_pt1(puzzle))
print(qn_pt2(puzzle))
