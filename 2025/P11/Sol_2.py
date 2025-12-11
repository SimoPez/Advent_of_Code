import time

start = time.time()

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

def n_paths(start, end, avoid):
    res = 0
    end_points = {end: 1}
    proceed = True
    while proceed:
        proceed = False
        new_end_points = {}
        for ep in end_points:
            next_eps = rev_links[ep]
            for next in next_eps:
                if next == start:
                    res += end_points[ep]
                elif next in rev_links and next not in avoid:
                    proceed = True
                    if next in new_end_points:
                        new_end_points[next] += end_points[ep]
                    else:
                        new_end_points[next] = end_points[ep]
        end_points = new_end_points
    return res

pw_0_0 = n_paths('svr', 'fft', ['out', 'dac'])
pw_0_1 = n_paths('fft', 'dac', ['out'])
pw_0_2 = n_paths('dac', 'out', [])

pw_1_0 = n_paths('svr', 'dac', ['out', 'fft'])
pw_1_1 = n_paths('dac', 'fft', ['out'])
pw_1_2 = n_paths('fft', 'out', [])

pw = pw_0_0*pw_0_1*pw_0_2 + pw_1_0*pw_1_1*pw_1_2

end = time.time()

print(f'{pw} in {end-start} s')