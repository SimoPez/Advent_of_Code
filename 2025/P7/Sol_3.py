f = open('Input_1.txt', 'r')
inp = f.read().splitlines()
f.close()

start = inp[0].index('S')
sols = [[start]]
for s in range(len(inp[-1])):
    for r in range(len(inp) - 1):
        new_sols = []
        for sol in sols:
            if inp[r][sol[-1]] == '^':
                new_sols.append(sol + [sol[-1] - 1])
                new_sols.append(sol + [sol[-1] + 1])
            else:
                new_sols.append(sol + [sol[-1]])
    sols = new_sols

pw = len(sols)
print(pw)