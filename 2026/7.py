with open("input_day7.txt", "r") as file:
    data = file.readlines()

at = {}
bet = {}
bet2 = {}
fro = {}
fro2 = {}

for l in data:
    l = l.strip().split(" ")
    if "NP" in l:
        print(l)
    if "at" in l:
        at[l[0]] = (int(l[-1][: l[-1].find(",")]), int(l[-1][l[-1].find(",") + 1 :]))
    elif "between" in l:
        if l[0] not in bet:
            bet[l[0]] = (l[-3], l[-1])
        elif l[0] not in bet2:
            bet2[l[0]] = [(l[-3], l[-1])]
        else:
            bet2[l[0]] += [(l[-3], l[-1])]
            continue
    elif "from" in l:
        if l[0] in fro:
            if l[-1] not in fro:
                fro[l[-1]] = (
                    l[0],
                    (-int(l[2][: l[2].find(",")]), -int(l[2][l[2].find(",") + 1 :])),
                )
            elif l[-1] not in fro2:
                fro2[l[-1]] = [
                    (
                        l[0],
                        (
                            -int(l[2][: l[2].find(",")]),
                            -int(l[2][l[2].find(",") + 1 :]),
                        ),
                    )
                ]
            else:
                fro2[l[-1]] += [
                    (
                        l[0],
                        (
                            -int(l[2][: l[2].find(",")]),
                            -int(l[2][l[2].find(",") + 1 :]),
                        ),
                    )
                ]
            continue
        fro[l[0]] = (
            l[-1],
            (int(l[2][: l[2].find(",")]), int(l[2][l[2].find(",") + 1 :])),
        )

# print(list(fro.items())[0])
if any(k in at or v[0] in at for k, v in fro.items()):
    print("correct")
if any(len([0 for k2 in [k, v[0], v[1]] if k2 in at]) > 1 for k, v in bet.items()):
    print("correct")
if any(k in at or any(v2[0] in at for v2 in v) for k, v in fro2.items()):
    print("correct")

while bet and fro:
    l = len(at)
    temp = {}
    for k, v in fro.items():
        if "NP" in k or "NP" in v:
            # print(k, v)
            pass
        if v[0] in at:
            at[k] = (at[v[0]][0] + v[1][0], at[v[0]][1] + v[1][1])
            if k in fro2:
                temp[k] = fro2[k].pop()
                if not len(fro2[k]):
                    fro2.pop(k)
            continue
        if k in at:
            if v[0] not in at:
                at[v[0]] = (at[k][0] - v[1][0], at[k][1] - v[1][1])
            if k in fro2:
                temp[k] = fro2[k].pop()
                if not len(fro2[k]):
                    fro2.pop(k)
            continue
        if k in fro2 and any(v2[0] in at for v2 in fro2[k]):
            temp[k] = fro2[k].pop()
            fro2[k].append(v)
            print(fro2[k], temp[k], v)
            l -= 1
        else:
            temp[k] = v
        # print(v)
        # print(at[k], at[v[0]])
    fro = temp
    temp = {}
    if l != len(at):
        pass
        # print("fro done, ", len(at), l)
    for k, v in bet.items():
        if k in bet2 and any(any(v2 in v for v2 in v1) for v1 in bet2[k]):
            for v1 in bet2[k]:
                for v2 in v1:
                    if v2 in v:
                        if v2 not in fro:
                            fro[v2] = (v[0] if v[0] != v2 else v[1], (0, 0))
                        elif v2 not in fro2:
                            fro2[v2] = [(v[0] if v[0] != v2 else v[1], (0, 0))]
                        else:
                            fro2[v2] += [(v[0] if v[0] != v2 else v[1], (0, 0))]
        if "X" in k or "X" in v:
            print(k, v)
        if v[0] in at and v[1] in at:
            at[k] = (
                (at[v[0]][0] + at[v[1]][0]) // 2,
                (at[v[0]][1] + at[v[1]][1]) // 2,
            )
            if k in bet2:
                temp[k] = bet2[k].pop()
                if not len(bet2[k]):
                    bet2.pop(k)
            continue
        if k in at:
            if v[0] in at:
                at[v[1]] = (
                    at[k][0] + abs(at[v[0]][0] - at[k][0]),
                    at[k][1] + abs(at[v[0]][1] - at[k][1]),
                )
            elif v[1] in at:
                at[v[0]] = (
                    at[k][0] + abs(at[v[1]][0] - at[k][0]),
                    at[k][1] + abs(at[v[1]][1] - at[k][1]),
                )
            else:
                temp[k] = v
                continue
            if k in bet2:
                temp[k] = bet2[k].pop()
                if not len(bet2[k]):
                    bet2.pop(k)
            continue
        if v[0] in fro and any(
            k == v2[0] or v[1] == v2[0] for v2 in [fro[v[0]]] + fro2.get(v[0], [])
        ):
            for v2 in [fro[v[0]]] + fro2.get(v[0], []):
                if k == v2[0]:
                    print("test1")
                if v[1] == v2[0]:
                    if k not in fro:
                        fro[k] = (v[1], (v2[1][0] // 2, v2[1][0] // 2))
                        print("test1")
                    elif k not in fro2:
                        fro2[k] = [(v[1], (v2[1][0] // 2, v2[1][0] // 2))]
                        print("test2")
                    else:
                        fro2[k] += [(v[1], (v2[1][0] // 2, v2[1][0] // 2))]
                        print("test3")
        if v[1] in fro and any(
            k == v2[0] or v[0] == v2[0] for v2 in [fro[v[1]]] + fro2.get(v[1], [])
        ):
            # for v2 in [v]+fro.get(k,[]):
            # print("test2")
            pass
        if k in bet2 and any(
            len([0 for k2 in [k, v2[0], v2[1]] if k2 in at]) > 1 for v2 in bet2[k]
        ):
            temp[k] = bet2[k].pop()
            bet2[k].append(v)
            print(temp[k], bet2[k])
            l -= 1
        else:
            temp[k] = v
        # print(v)
        # print(at[k], at[v[0]], at[v[1]])
    bet = temp
    # print("bet done, ", len(bet))
    if "SHOVEL" in at and "X" in at:
        break
    if l == len(at):
        print(len(bet2), len(fro2))
        break
print(at["SHOVEL"])
print(at["X"])
1 / 0
orders = []
for k1 in bet:
    if k1 in bet2 and any(any(v2 in bet[k1] for v2 in v1) for v1 in bet2[k1]):
        print("yes2")
    for k2 in bet:
        if (
            len(
                [
                    0
                    for k in [k1, bet[k1][0], bet[k1][1]]
                    if k in [k2, bet[k2][0], bet[k2][1]]
                ]
            )
            > 1
        ):
            nl = []
            if bet[k1][0] != k2:
                nl.append(bet[k1][0])

            print("yes")
            orders.append(nl)
