# 2026-1

### Part 1

ids = {}

with open("2026-1-input.txt", 'r') as f:
    lines = f.readlines()
    for line in lines:
        index = int(line)
        if index in ids:
            ids[index] += 1
        else:
            ids[index] = 1
        
    s = sorted(ids.items(), key=lambda item: item[1], reverse=True)
    print(s[0][0] * s[1][0] * s[2][0])

## part 2
    print(s[-1][0] * s[-2][0] * s[-3][0])
    