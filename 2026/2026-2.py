# 2026-2

### Part 1
#roygbv is a mod6 problem

#return [0,5] index
def index_roygbv(char):
    return "roygbv".find(char)

steps = 0
current = 'r'
with open("2026-2-input.txt", 'r') as f:
    lines = f.readlines()
    for instruction in lines[0]:
        curr = index_roygbv(current)
        inst = index_roygbv(instruction)
        ## probably can find a more elegant pattern idk?
        if inst == curr:
            steps += 6
        elif inst > curr:
            steps += inst - curr 
        else:
            steps += 6 - curr + inst
            
        current = instruction
    print("Steps:", steps)
    
    #part 2
    
def sort_roygbv(char):
    return "oygbvr".find(char)
    
steps = 0
current = 'r'

with open("2026-2-input.txt", "r") as f:
    in_string = f.readline()
    sorted_string = "".join(sorted(in_string, key=sort_roygbv, reverse=True))
    print(sorted_string)
    
    for instruction in sorted_string:
        curr = index_roygbv(current)
        inst = index_roygbv(instruction)
        ## probably can find a more elegant pattern idk?
        if inst == -1: #dunno how this wasn't encountered in part 1 lol
            continue
        if inst == curr:
            steps += 6
        elif inst > curr:
            steps += inst - curr 
        else:
            steps += 6 - curr + inst
            
        current = instruction
    print("Steps:", steps)