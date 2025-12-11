f = open('Input_1.txt', 'r')
inp = f.read().splitlines()
f.close()

start = inp[0].index('S')
beams = [start]
pw = 0
for c in range(1,len(inp)):
    new_beams = []
    for b in beams:
        if inp[c][b] == '^':
            new_beams.append(b-1)
            new_beams.append(b+1)
            pw += 1
        else:
            new_beams.append(b)
    beams = list(set(new_beams))

print(pw)