with open("input_day11.txt", "r") as file:
    data = [l.strip() for l in file]

acc = 2026
for l in data:
    l = l.split()
    if len(l) > 5 and not (
        l[-2] == "<" and acc < int(l[-1]) or l[-2] == ">" and acc > int(l[-1])
    ):
        continue

    if l[3] == "+":
        acc += int(l[4])
    else:
        acc = int(l[2]) - acc

print(acc)


def compare(l, num):
    return l[-2] == "<" and num < int(l[-1]) or l[-2] == ">" and num > int(l[-1])


def apply(l, num):
    new_num = num
    if l[3] == "+":
        new_num -= int(l[4])
    else:
        new_num = int(l[2]) - num
    return new_num


accs = {2026}
for s in data[::-1]:
    l = s.split()
    if len(l) <= 5:
        accs = {apply(l, num) for num in accs}
        print(data.index(s), len(accs))
        continue
    new_accs = set()
    for acc in accs:
        new_num = acc
        if l[3] == "+":
            new_num -= int(l[4])
        else:
            new_num = int(l[2]) - acc

        if compare(l, new_num):
            new_accs.add(new_num)
        if not compare(l, acc):
            new_accs.add(acc)
    accs = new_accs
    print(data.index(s), len(accs))

print(len(accs))
