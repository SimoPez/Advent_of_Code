f = open("Input_1.txt", "r")
inp = f.read().splitlines()
f.close()

pw = 0
pos = 50
for rot in inp:
    val = int(rot[1:])
    if rot[0] == "L":
        noise = 0
        if pos == 0:
            noise = -1
        pos = pos - val
        if pos <= 0:
            pos = -pos
            pw += (pos//100) + 1 + noise
            pos = (-pos) % 100
    else:
        pos = pos + val
        if pos >= 100:
            pw += (pos//100)
            pos = pos % 100

print(pw)