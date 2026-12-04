# 2026-3

squares = 0
maps = []

# makes a smaller MxM sub array which is also square
def make_array(in_array, s_r, s_c, M):
    N = len(in_array)
    return [row[s_c:s_c + M] for row in in_array[s_r:s_r + M]]

def has_square(in_array):
    if (in_array[0][0] == '#' and
    in_array[0][-1] == '#' and
    in_array[-1][0] == '#' and 
    in_array[-1][-1] == '#'):
        return 1
    return 0
    
def has_square_2(in_array):
    N = len(in_array)
    num = 0
    
    # in square of size N, you can do a shift N - 2 times
    # eg in a 5x5, the top left tree can shift right 0, 1, 2, 3, but not 4
    # cos that will just go to the top right tree's position
    for step in range(N - 1):
            if (in_array[0][0 + step] == '#' and
                in_array[0 + step][-1] == '#' and
                in_array[-1 - step][0] == '#' and 
                in_array[-1][-1 - step] == '#'): num += 1
    
    return num
    
with open("2026-3-input.txt", 'r') as f:
    lines = f.readlines()
    for line in lines:
        maps.append(list(line.strip()))
        
    
    # thankfully it's a square input
    size = len(maps)
    
    for row in range(0, size):
        for col in range(0, size):
            for M in range(2, size + 1 - max(row, col)):
                # print("Row:", row, "Col:", col, "Size:", M)
                # part 1: 
                # if has_square(make_array(maps, row, col, M)): squares += 1
                # part 2:
                squares += has_square_2(make_array(maps, row, col, M))
                
    print("Squares:", squares)