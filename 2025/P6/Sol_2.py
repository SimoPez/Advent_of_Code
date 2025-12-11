f = open('Input_1.txt', 'r')
inp = f.read().splitlines()
f.close()

ndig = len(inp) - 1
ops = inp[-1]

pw = 0

ns = []

for i in range(len(inp[0])):
    if ops[i] != ' ':
        ns.append([ops[i]])
    ns[-1].append(''.join([inp[k][i] for k in range(ndig)]).strip())

for op in ns:
    if op[0] == '+':
        res = 0
    else:
        res = 1
    for r in op[1:]:
        if r != '':
            if op[0] == '+':
                res += int(r)
            else:
                res *= int(r)
    pw += res

print(pw)