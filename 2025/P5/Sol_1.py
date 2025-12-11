f = open('Input_1.txt', 'r')
inp = f.read().splitlines()
f.close()

sep = inp.index('')

ranges = inp[:sep]
ingr = inp[sep+1:]

pw = 0
for ing in ingr:
    fresh = False
    n = int(ing)
    for r in ranges:
        rang = r.split('-')
        n1 = int(rang[0])
        n2 = int(rang[1])
        if n1 <= n and n2 >= n:
            fresh = True
            break
    if fresh:
        pw += 1

print(pw)