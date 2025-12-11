f = open('Input_1.txt', 'r')
inp = f.read().splitlines()
f.close()

reds = [(int(i.split(',')[0]), int(i.split(',')[1])) for i in inp]

pw = 0
for i in range(len(reds)-1):
    for j in range(i+1, len(reds)):
        area = (abs(reds[i][0]-reds[j][0])+1)*abs((reds[i][1]-reds[j][1])+1)
        if area > pw:
            pw = area

print(pw)