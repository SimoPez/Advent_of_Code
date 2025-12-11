f = open("Input_1.txt","r")
banks = f.read().splitlines()
f.close()

def find_n(line, n1, n2):
    if n1 in line and n2 in line:
        if n1 != n2 and line.index(n1) < len(line) - 1 and n2 in line[line.index(n1)+1:] or n1 == n2 and line.count(n1) >= 2:
            return True
    return False

pw = 0
for b in banks:
    line = [b[i] for i in range(len(b))]
    print(line)
    for n1 in list(range(1,10))[::-1]:
        for n2 in list(range(1,10))[::-1]:
            if find_n(line, str(n1), str(n2)):
                pw += 10*n1 + n2
                print(10*n1 + n2)
                break
        if find_n(line, str(n1), str(n2)):
            break

print(pw)