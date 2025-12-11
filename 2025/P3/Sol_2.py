f = open("Input_1.txt","r")
banks = f.read().splitlines()
f.close()

def find_n(line, n1, n2):
    if n1 in line and n2 in line:
        if n1 != n2 and line.index(n1) < len(line) - 1 and n2 in line[line.index(n1)+1:] or n1 == n2 and line.count(n1) >= 2:
            return True
    return False

tot = 12
pw = 0
for b in banks:
    start = 0
    bank = [int(b[i]) for i in range(len(b))]
    print(bank)
    vals = []
    prev_start = 0
    for i in range(tot):
        usable = bank[start:len(bank)-tot+i+1]
        n = max(usable)
        vals.append(n)
        start = usable.index(n) + prev_start + 1
        prev_start = start
    print(sum([10**(tot-1-i)*vals[i] for i in range(tot)]))
    pw += sum([10**(tot-1-i)*vals[i] for i in range(tot)])

print(pw)