
instructions = 0

# string length is quite short, so we can think about factorisation for the string index

with open("2026-4-input.txt", 'r') as f:
    lines = f.readlines()
    for line in lines:
        inst = 0
        
        string = line.strip()
        
        unique_letters = set()
        indexes = dict() #key: index, value: letter
        ## add all the letters and their respective indexes first
        for index, char in enumerate(string):
            if char != '?':
                i = index + 1 # make it 1-indexed
                unique_letters.add(char)
                indexes[i] = char
                        
                     
        if len(unique_letters) <= 1:
            instructions += 1
            # print(string, "Instructions needed:", 1)
            continue 
            
        
        # smallest number of instructions to largest number of instructions
        for N in range(len(unique_letters), len(string)+1):
            modulo_map = {}
            is_ok = True
            # print(string, "Trying N of size:", N)
            for k,v in indexes.items():
                i = k%N 
                # print(k, "mod", N, "=", i)
                if i not in modulo_map:
                    modulo_map[i] = v
                elif i in modulo_map and modulo_map[i] != v: 
                    is_ok = False
            if is_ok:
                instructions += N 
                # print(string, "Instructions needed:", N)
                break
            
        
print("Total instructions:", instructions)