f = open('Input_1.txt', 'r')
inp = f.read().splitlines()
f.close()

start = inp[0].index('S')
sols = [[start]]
struct = [[0 for j in range(len(inp[0]))] for i in range(len(inp))]
struct[0][start] = 1
for r in range(len(inp)-1):
    for c in range(len(inp[0])):
        if inp[r+1][c] == '^':
            struct[r+1][c-1] += struct[r][c]
            struct[r+1][c+1] += struct[r][c]
        else:
            struct[r+1][c] += struct[r][c]

pw = sum(struct[-1])
print(pw)