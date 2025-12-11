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
        t = False
        for n_rep in range(2,l+1):
            if l % n_rep == 0:
                d = l//n_rep
                list_l = [sn[d*i:d*(i+1)] for i in range(n_rep)]
                if all([i == list_l[0] for i in list_l]):
                    t = True
        if t:
            pw += n
                    
print(pw)