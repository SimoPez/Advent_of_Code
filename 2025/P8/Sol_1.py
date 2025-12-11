f = open('Input_1.txt', 'r')
inp = f.read().splitlines()
f.close()

def dist_3d(a, b):
    return sum([(a[i]-b[i])**2 for i in range(len(a))])

pos = [[int(j) for j in i.split(',')] for i in inp]
#dists = [[0 for i in range(len(pos))] for j in range(len(pos))]

dists = {}

for i in range(len(pos) - 1):
    for j in range(i+1, len(pos)):
        dist = dist_3d(pos[i], pos[j])
        if dist not in dists.keys():
            dists[dist] = [(i,j)]
        else:
            dists[dist].append((i,j))
            print('AAAAAAA')

ks = sorted(dists.keys())
circuits = {} #Node: circuit ID
for i in range(len(pos)):
    circuits[i] = 0
circs = {0: [i for i in range(len(pos))]} #Circuit ID: nodes
next_circuit = 1
n_eq = 0
for n in range(1000):
    k = ks[n]
    link = dists[k][0]
    c0 = circuits[link[0]]
    c1 = circuits[link[1]]
    if c0 == 0 and c1 == 0:
        circuits[link[0]] = next_circuit
        circuits[link[1]] = next_circuit
        circs[0].remove(link[0])
        circs[0].remove(link[1])
        circs[next_circuit] = [link[0], link[1]]
        next_circuit += 1
    elif c0 == 0:
        circuits[link[0]] = c1
        circs[0].remove(link[0])
        circs[c1].append(link[0])
    elif c1 == 0:
        circuits[link[1]] = c0
        circs[0].remove(link[1])
        circs[c0].append(link[1])
    elif c0 == c1:
        n_eq += 1
    else:
        for i in circs[c1]:
            circuits[i] = c0
        circs[c0] = circs[c0] + circs[c1]
        circs.pop(c1)

circ_sizes = sorted([len(circs[k]) for k in circs.keys()], reverse=True)
pw = circ_sizes[1] * circ_sizes[2] * circ_sizes[3]
print(pw)
#print(n_eq)
#print(circs)