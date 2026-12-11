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


def fix_instr(data):
    delims = []
    diffs = [0]
    neg = False
    for s in data:
        l = s.split()
        if len(l > 5):
            n = int(l[-1])
            i = 0
            if l[-2] == "<":
                for delim in delims:
                    if n <= delim:
                        i = delims.index(delim) - 1
            else:
                for delim in delims[::-1]:
                    if n >= delim:
                        i = delims.index(delim) + 1
            delims.insert(i, n)
            # TODO:
            continue
        if l[3] == "+":
            diffs = [d + int(l[4]) for d in diffs]
        else:
            neg = not neg
            diffs = [int(l[2]) - d for d in diffs]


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
