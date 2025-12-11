f = open('Input_1.txt', 'r')
inp = f.read().splitlines()
f.close()
rows = [[int(e) for e in i.split(' ') if e != ''] for i in inp[:-1]]
ops = [e for e in inp[-1].split(' ') if e != '']

pw = 0
for i in range(len(ops)):
    if ops[i] == '+':
        res = 0
    else:
        res = 1
    for r in rows:
        if ops[i] == '+':
            res += r[i]
        else:
            res *= r[i]
    pw += res

print(pw)