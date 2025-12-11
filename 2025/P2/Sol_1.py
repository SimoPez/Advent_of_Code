import math
f = open("Input_1.txt", "r")
inp = f.read()
f.close()
ranges = inp.split(",")
pw = 0
for r in ranges:
    ns = r.split("-")
    n1 = int(ns[0])
    n2 = int(ns[1])
    for n in range(n1, n2 + 1):
        sn = f'{n}'
        l = len(sn)
        if l % 2 == 0:
            if sn[:l//2] == sn[l//2:]:
                pw += n
print(pw)