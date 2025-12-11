f = open("Input_1.txt", "r")
inp_r = f.read().splitlines()
f.close()

w = len(inp_r[0])
h = len(inp_r)

inp = ['.'*(w+2)] + ['.' + inp_r[i] + '.' for i in range(h)] + ['.'*(w+2)]
pw = 0
for c in range(1, w+1):
    for r in range(1, h+1):
        if inp[r][c] == "@":
            neighbs = [inp[r+i][c+j] for i in [-1,0,1] for j in [-1,0,1]]
            if neighbs.count("@") < 5:
                pw += 1
             
print(pw)