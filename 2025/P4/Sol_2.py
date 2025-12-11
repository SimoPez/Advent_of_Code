f = open("Input_1.txt", "r")
inp_r = f.read().splitlines()
f.close()

w = len(inp_r[0])
h = len(inp_r)

inp = ['.'*(w+2)] + ['.' + inp_r[i] + '.' for i in range(h)] + ['.'*(w+2)]
pw = 0

def remove_rolls(grid, w, h):
    new_grid = grid
    rem = 0
    for c in range(1, w+1):
        for r in range(1, h+1):
            if grid[r][c] == "@":
                neighbs = [grid[r+i][c+j] for i in [-1,0,1] for j in [-1,0,1]]
                if neighbs.count("@") < 5:
                    rem += 1
                    new_grid[r] = new_grid[r][:c] + '.' + new_grid[r][c+1:]
    return rem, new_grid

add, n_inp = remove_rolls(inp, w, h)
while add > 0:
    pw += add
    inp = n_inp
    add, n_inp = remove_rolls(inp, w, h)
             
print(pw)