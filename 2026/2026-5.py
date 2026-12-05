
# higher-order function
buttons = []

def octal(num):
    out = oct(num)
    return int(out[2:])
    
def bksp(num):
    out = str(num)[:-1]
    return int(out) if out != "" else 0

def get_button_fn(button_string):
    b = button_string.strip('[').strip(']')

    if b[0] == '*':
        A = int(b[1:])
        def multA(num):
            return num * A
        return multA
        
    elif b[0] == '/':
        A = int(b[1:])
        def divA(num):
            return num // A 
        return divA
        
    elif b.find("->") != -1:
        A = int(b.split("->")[0])
        B = int(b.split("->")[1])
        
        def changeAB(num):
            
            out = ""
            for char in str(num):
                if int(char) == int(A):
                    out += str(B) 
                else:
                    out += char
            return int(out)
        return changeAB
        
    elif b == "oct":
        return octal
    
    elif b == "bksp":
        return bksp
        
    else: #add [A]
        def addA(num):
            out = str(num) + str(b)
            return int(out)
        return addA
        
from itertools import product 

with open("2026-5-input.txt", 'r') as f:
    lines = f.readlines()
    button_input = lines[1].split() # 0 is sample input, 1 is actual input
    for button_string in button_input:
        buttons.append(get_button_fn(button_string))
        
    # now test all 3-combinations
    fnp3 = list(product(buttons, repeat=3))
    unique_num = set()
    for tup in fnp3:
        num = 0
        for fn in tup:
            num = fn(num)
        
        unique_num.add(num)
    
    print(sorted(list(unique_num)))
    print("Part 1 Total:", sum(unique_num))
# part 2
    visited_num = set()
    # idea is you think about starting points, if youre given [9] you can only go 0 to 9
    # in input, you have [7] and [9], so first pass is 0 -> 7, 9
    # second pass is [7,9] -> ???
    start_num = set()
    start_num.add(0)
    
    while start_num:
        num = start_num.pop()
        visited_num.add(num)
        
        for fn in buttons:
            out = fn(num)
            if len(str(out)) > 4: continue
            if out in visited_num: continue 
            start_num.add(out)
    
    print("Part 2 total:", sum(visited_num))