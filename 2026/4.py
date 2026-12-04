with open("input_day4.txt", "r") as file:
    data = file.readlines()

d2 = ""
p = 0
for l in data:
    l = l.strip()
    d2 += l
    if l == "?" * len(l):
        p += 1
        continue
    si = 0
    test = ""
    acc = False
    while not acc:
        si += 1
        test = "?" * si
        acc = True
        for i, c in enumerate(l):
            ind = i % si
            if c == "?" or test[ind] == c:
                continue
            if test[ind] == "?":
                test = test[:ind] + c + test[ind + 1 :]
                continue
            acc = False
            break
    p += si

print(p)

si = 0
test = ""
acc = False
while not acc:
    si += 1
    test = "?" * si
    acc = True
    for i, c in enumerate(d2):
        ind = i % si
        if c == "?" or test[ind] == c:
            continue
        if test[ind] == "?":
            test = test[:ind] + c + test[ind + 1 :]
            continue
        acc = False
        break
print(si)
