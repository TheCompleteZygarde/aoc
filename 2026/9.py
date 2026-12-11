from collections import Counter


with open("input2_day9.txt", "r") as file:
    data = [l.strip() for l in file]

sym = "|-F7 LJ"

def get_sym(data, i, groups=None):
    if data[i[0]][i[1]] == "#":
        return None
    group = None
    if groups:
        for g in groups:
            if i in g:
                group = g
                break

    pos = ["u", "u", "u", "u"]
    if i[0] == 0:
        pos[0] = "f"
    if i[1] == 0:
        pos[3] = "f"
    if i[0] >= len(data) - 1:
        pos[2] = "f"
    if i[1] >= len(data[i[0]]) - 1:
        pos[1] = "f"

    l = [["J", "L", "-"], ["L", "F", "|"], ["7", "F", "-"], ["J", "7", "|"]]

    for ii, (y, x) in enumerate(((-1, 0), (0, 1), (1, 0), (0, -1))):
        if pos[ii] != "u":
            continue
        pa = (i[0] + y, i[1] + x)
        p = data[i[0] + y][i[1] + x]
        if p in l[ii] or p == "#":
            pos[ii] = "f"
        elif p not in l[ii] and p != ".":
            pos[ii] = "t"
        elif group and pa in group:
            pos[ii] = "f"

    c = None
    f = Counter(pos)["f"] == 2
    t = Counter(pos)["t"] == 2
    if f or t:
        l = ["L|J", "F-L", "7|F"]
        for ia, d in enumerate(pos):
            if d == "t" or d == "u" and f:
                for ib, d2 in enumerate(pos[ia + 1 :]):
                    if d2 == "t" or d2 == "u" and f:
                        c = l[ia][ib]
                        # print(i, pos, c, (ia, ib))
                        break
                break

    return c


change = True
while change:
    for l in data:
        print(l.strip())

    change = False
    tmp = []
    for y, l in enumerate(data):
        l = l.strip()
        nl = ""
        for x, c in enumerate(l):
            if c != ".":
                nl += c
                continue
            nc = get_sym(data, (y, x))
            if nc is None:
                nl += "."
            else:
                nl += nc
                change = True
        tmp.append(nl)
    print()
    data = tmp

t = 0
sym = "|-F7 LJ"
for y, l in enumerate(data):
    for x, c in enumerate(l):
        if c not in sym:
            continue
        tmp = sym.index(c) * 2 + 1
        if tmp == 1:
            tmp += 1
        fac = 1 + y + 1000 * x
        t += tmp * fac

print(t)


def group_pos(data, pos):
    conns = ["F7|", "7J-", "LJ|", "FL-"]
    diffs = ((-1, 0), (0, 1), (1, 0), (0, -1))
    con = ["u", "u", "u", "u"]

    if pos[0] == 0:
        con[0] = "f"
    if pos[1] == 0:
        con[3] = "f"
    if pos[0] >= len(data) - 1:
        con[2] = "f"
    if pos[1] >= len(data[pos[0]]) - 1:
        con[1] = "f"

    for i, (y, x) in enumerate(diffs):
        if con[i] != "u":
            continue
        if data[pos[0] + y][pos[1] + x] in conns[i]:
            con[i] = "t"
            # print(pos[0] + y, pos[1] + x)

    # for l in data[pos[0] - 1 : pos[0] + 2]:
    #    print(l[pos[1] - 1 : pos[1] + 2])
    # print(pos, con)
    return {(pos[0] + y, pos[1] + x) for i, (y, x) in enumerate(diffs) if con[i] == "t"}


def merge_groups(groups, conns, pos):
    if not any(c in g for c in conns | set([pos]) for g in groups):
        return groups + [set(conns | set([pos]))]
    conn_group = set(conns | set([pos]))
    other_groups = []
    for g in groups:
        if g & conn_group:
            conn_group = conn_group | g
        else:
            other_groups.append(g)
    l = other_groups + [conn_group] if conn_group else other_groups
    # a = True
    # for g in groups:
    #    if g in conn_groups:
    #        if not a:
    #            continue
    #        l.append(set([b for gr in conn_groups for b in gr] + [pos]))
    #        continue
    #    l.append(g)
    # l = [
    #    a := False or set([b for gr in conn_groups for b in gr] + [pos])
    #    if g in conn_groups
    #    else set(g)
    #    for g in groups
    #    if a or g not in conn_groups
    # ]
    # print(len(conn_groups), len(conns))
    # if len(l) < len(groups):
    #    print("YES")
    # print(len(l), len(groups))
    # print(l)
    # print(groups)
    assert len(l) <= len(groups), (l, groups)

    return l


def cleanup(data, groups):
    new_groups = []
    for y, line in enumerate(data):
        for x, c in enumerate(line):
            if c == "." or c == "#":
                continue
            if not any((y, x) in g for g in groups):
                new_groups.append(set([(y, x)]))

    for a in groups:
        t = True
        for b in groups[groups.index(a) + 1 :]:
            if any(c in b for c in a):
                print("FAIL")
                t = False
                new_groups.append(a | b)
        if t:
            new_groups.append(a)
    return new_groups


change = True
first = True
groups = []
while change:
    for l in data:
        print(l.strip())

    change = False
    tmp = []
    for y, l in enumerate(data):
        l = l.strip()
        nl = ""
        for x, c in enumerate(l):
            if first and c != "#":
                g = group_pos(data, (y, x))
                groups = merge_groups(groups, g, (y, x))
            if c != ".":
                nl += c
                continue
            g = group_pos(data, (y, x))
            groups = merge_groups(groups, g, (y, x))
            nc = get_sym(data, (y, x), groups)
            if nc is None:
                nl += "."
            else:
                nl += nc
                change = True
        # print(groups, len(groups), y)
        tmp.append(nl)
    # print()
    first = False
    groups = cleanup(data, groups)
    print()
    if not change:
        # Solve manually, there is some bug I cannot find
        dots = []
        for l in data:
            if "." in l:
                for i,c in enumerate(l):
                    if c=='.':
                        dots.append((data.index(l), i))
        for dot in dots:
            print()
            print(dot)
            for l in data[dot[0] - 5 : dot[0] + 6]:
                print(l[dot[1] - 5 : dot[1] + 6])
            i2 = (dot[0],dot[1])
            for g in groups:
                if dot in g:
                    if i2 in g:
                        print('Same!')
                    if len(g) < 10:
                        print(g)
                    else:
                        print(len(g))
                if i2 in g:
                    if len(g) < 10:
                        print(g)
                    else:
                        print(len(g))
            inp = input()
            if inp[0] in sym:
                tmp[dot[0]] = tmp[dot[0]][:dot[1]] + inp[0] + tmp[dot[0]][dot[1]+1:]
                change = True
                g = group_pos(data, (dot[0], dot[1]))
                groups = merge_groups(groups, g, (dot[0], dot[1]))
            elif inp[0] == 'c':
                break
    data = tmp





t = 0
for y, l in enumerate(data):
    for x, c in enumerate(l):
        if c not in sym:
            continue
        tmp = sym.index(c) * 2 + 1
        if tmp == 1:
            tmp += 1
        fac = 1 + y + 1000 * x
        t += tmp * fac

print()
for l in data:
    print(l)
print(t)
print(len(groups))
test = True


for l in data:
    if "." in l:
        i = (data.index(l), l.index("."))
        i2 = (data.index(l), l.index(".", i[1] + 1))
        print(i, i2)

        for l in data[i[0] - 5 : i[0] + 3]:
            print(l[i[1] - 5 : i[1] + 3])

        for g in groups:
            if i in g:
                if len(g) < 10:
                    print(g)
                else:
                    print(len(g))
            if i2 in g:
                if len(g) < 10:
                    print(g)
                else:
                    print(len(g))
