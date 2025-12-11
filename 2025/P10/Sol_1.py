import minizinc
from minizinc import Instance, Model, Solver

f = open('Input_1.txt', 'r')
inp = f.read().splitlines()
f.close()

def min_switches(light, button):
    model = []
    model.append('include "globals.mzn";\n')
    model.append(f'array[0..{len(button)-1}] of var 0..1: n_switches;\n')
    effects = []
    for b in range(len(button)):
        effect = [0 for i in range(len(light))]
        for e in button[b]:
            effect[e] = 1
        effects = effects + effect
    model.append(f'array[0..{len(button)-1}, 0..{len(light)-1}] of var 0..1: buttons = array2d(0..{len(button)-1}, 0..{len(light)-1}, {effects});\n')
    goal = [0 for i in range(len(light))]
    for i in range(len(light)):
        if light[i] == '#':
            goal[i] = 1
    model.append(f'array[0..{len(light)-1}] of var 0..1: goal = array1d(0..{len(light)-1}, {goal});\n')
    model.append(f'constraint forall(i in 0..{len(light)-1})((sum([n_switches[j]*buttons[j,i] | j in 0..{len(button)-1}])) mod 2 = goal[i]);\n')
    model.append(f'var int: objective = sum(n_switches);\n')
    model.append(f'solve minimize objective;\n')
    model = ''.join(model)

    mzn = Model()
    mzn.add_string(model)

    gecode = Solver.lookup("gecode")

    instance = Instance(gecode, mzn)

    result = instance.solve()
    return(result)

pw = 0
lights = []
buttons = []
joltages = []
for i in range(len(inp)):
    buttons.append([])
    line = inp[i].split(' ')
    for l in line:
        if l[0] == '[':
            lights.append(l[1:-1])
        elif l[0] == '(':
            buttons[-1].append([int(n) for n in l[1:-1].split(',')])
        else:
            joltages.append([int(n) for n in l[1:-1].split(',')])

for i in range(len(lights)):
    res = min_switches(lights[i], buttons[i])
    pw += sum(res['n_switches'])

print(pw)
