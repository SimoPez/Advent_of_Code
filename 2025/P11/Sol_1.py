f = open('Input_1.txt', 'r')
inp = f.read().splitlines()
f.close()

links = {}
rev_links = {}
for line in inp:
    l = line.split(' ')
    l[0] = l[0][:-1]
    links[l[0]] = l[1:]
    for el in l[1:]:
        if el not in rev_links:
            rev_links[el] = [l[0]]
        else:
            rev_links[el].append(l[0])

pw = 0
end_points = {'out': 1}
proceed = True
while proceed:
    proceed = False
    new_end_points = {}
    for ep in end_points:
        next_eps = rev_links[ep]
        for next in next_eps:
            if next == 'you':
                pw += end_points[ep]
            elif next in rev_links:
                proceed = True
                if next in new_end_points:
                    new_end_points[next] += end_points[ep]
                else:
                    new_end_points[next] = end_points[ep]
    end_points = new_end_points

print(pw)