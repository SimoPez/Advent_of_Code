f = open("Input_1.txt", "r")
inp = f.read().splitlines()
f.close()

pw = 0
pos = 50
for rot in inp:
    val = int(rot[1:])
    if rot[0] == "L":
        pos = (pos - val) % 100
    else:
        pos = (pos + val) % 100
    if pos == 0:
        pw += 1

print(pw)