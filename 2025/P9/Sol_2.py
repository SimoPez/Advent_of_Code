f = open('Input_1.txt', 'r')
inp = f.read().splitlines()
f.close()

print('0')

reds = [(int(i.split(',')[0]), int(i.split(',')[1])) for i in inp]
path = {}
for i in range(len(reds)):
    red = reds[i]
    prev = reds[(i-1) % len(reds)]
    succ = reds[(i+1) % len(reds)]
    next = reds[(i+2) % len(reds)]
    if succ[0] == red[0]:
        if red[0] not in path:
            path[red[0]] = [[min([red[1], succ[1]]), max(red[1], succ[1])]]
        else:
            path[red[0]].append([min([red[1], succ[1]]), max(red[1], succ[1])])
        if succ[1] > red[1]:
            if prev[0] < red[0]:
                path[red[0]][-1].append(False)
            else:
                path[red[0]][-1].append(True)
            if next[0] < succ[0]:
                path[red[0]][-1].append(False)
            else:
                path[red[0]][-1].append(True)
        else:
            if next[0] < succ[0]:
                path[red[0]][-1].append(True)
            else:
                path[red[0]][-1].append(False)
            if prev[0] < red[0]:
                path[red[0]][-1].append(True)
            else:
                path[red[0]][-1].append(False)
    else:
        for j in range(min([red[0], succ[0]]) + 1, max(red[0], succ[0])):
            if j not in path:
                path[j] = [[red[1]]]
            else:
                path[j].append([red[1]])

for k in path:
    path[k] = sorted(path[k])
    line = path[k]
    couples_ind = []
    to_link = True
    while to_link:
        to_link = False
        line = path[k]
        for i in range(len(line)):
            if len(line[i]) == 4:
                if line[i][2] and i > 0:
                    new_l = line[i-1] + [line[i][1], False, line[i][3]]
                    path[k] = line[:i-1] + [new_l] + line[i+1:]
                    to_link = True
                    break
                if line[i][3] and i < len(line) - 1:
                    if len(line[i+1]) == 1:
                        new_l = [line[i][0], line[i+1][0], line[i][2], False]
                        path[k] = line[:i] + [new_l] + line[i+2:]
                    else:
                        new_l = [line[i][0], line[i+1][1], line[i][2], line[i+1][3]]
                        path[k] = line[:i] + [new_l] + line[i+2:]
                    to_link = True
                    break
    new_line = []
    skip = False
    for i in range(len(path[k])):
        if len(path[k][i]) == 4:
            new_line.append(path[k][i][:2])
        elif not skip:
            new_line.append([path[k][i][0], path[k][i+1][0]])
            skip = True
        else:
            skip = False
    path[k] = new_line

print('1')

rects = []
for i in range(len(reds)-1):
    for j in range(i+1, len(reds)):
        area = (abs(reds[i][0]-reds[j][0])+1)*abs((reds[i][1]-reds[j][1])+1)
        top_corner = [min([reds[i][0],reds[j][0]]), min([reds[i][1],reds[j][1]])]
        bottom_corner = [max([reds[i][0],reds[j][0]]), max([reds[i][1],reds[j][1]])]
        rects.append([area, top_corner, bottom_corner])

max_areas = sorted(rects, reverse=True)

n = 0
print(len(max_areas))
for area in max_areas:
    print(n)
    n += 1
    pw = area[0]
    top = area[1]
    bottom = area[2]
    found = True
    for row in range(top[0], bottom[0]+1):
        if row not in path:
            found = False
            break
        else:
            found = False
            for l in path[row]:
                if l[0] <= top[1] and l[1] >= bottom[1]:
                    found = True
            if found == False:
                break
    if found:
        print(pw)
        break