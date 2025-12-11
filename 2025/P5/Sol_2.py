f = open('Input_1.txt', 'r')
inp = f.read().splitlines()
f.close()

sep = inp.index('')

ranges = inp[:sep]

n_ranges = [(int(r.split('-')[0]), int(r.split('-')[1])) for r in ranges]
f_range = []

for r in n_ranges:
    s = 0
    e = 0
    for f in f_range:
        if r[0] > f[1]:
            s += 1
        if r[1] > f[1]:
            e += 1
    if s == len(f_range):
        f_range.append(r)
    elif r[1] < f_range[s][0]:
        f_range.insert(s, r)
    elif e == len(f_range):
        n_r = (min(r[0], f_range[s][0]), r[1])
        f_range = f_range[:s] + [n_r]
    elif r[1] < f_range[e][0]:
        n_r = (min(r[0], f_range[s][0]), r[1])
        f_range = f_range[:s] + [n_r] + f_range[e:]
    else:
        n_r = (min(r[0], f_range[s][0]), max(r[1], f_range[e][1]))
        f_range = f_range[:s] + [n_r] + f_range[e+1:]

pw = 0
for f in f_range:
    pw += f[1] - f[0] + 1

print(pw)
#print(f_range)