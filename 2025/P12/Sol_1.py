f = open('Input_1.txt', 'r')
inp = f.read().splitlines()
f.close()

goals = []
for l in inp[30:]:
    line = l.split(' ')
    rect = line[0][:-1].split('x')
    area = int(rect[0])*int(rect[1])
    boxes = [int(b) for b in line[1:]]
    goals.append([area, boxes])

areas = [7,7,7,5,6,7]
wasted_area_singles = [2,2,2,4,3,2]
wasted_area_pairs = [1,2,2,0]

pw = 0
for goal in goals:
    area = goal[0]
    n_box = goal[1]
    min_area = sum([areas[i]*n_box[i] for i in range(6)])
    wasted_area = 0
    n_0_1 = min([n_box[0], n_box[1]])
    n_2_2 = n_box[2]//2
    n_3_3 = n_box[3]//2
    n_4_4 = n_box[4]//2
    wasted_area += n_0_1
    wasted_area += n_2_2*2
    wasted_area += n_3_3*2
    wasted_area += n_box[5]*2
    wasted_area += (n_box[2]%2)*2
    wasted_area += (n_box[3]%2)*4
    wasted_area += (n_box[4]%2)*3
    if n_box[0] > n_0_1:
        wasted_area += (n_box[0]-n_0_1)*2
    else:
        wasted_area += (n_box[1]-n_0_1)*2
    total_area = min_area + wasted_area
    if total_area <= area:
        pw += 1
print(pw)