import math
import os

with open("input_day6.txt", "r") as file:
    data = file.readlines()

connections = {}
for l in data:
    l = l.strip()
    ind = l[: l.find("-")]
    ids = set(l[l.find("-") + 1 :].split(","))
    if ind not in connections:
        connections[ind] = set()
    connections[ind] = connections[ind] | ids
    for id in ids:
        connections[id] = connections[id] | {ind} if id in connections else {ind}


length = int(math.sqrt(len(connections)))

mat = [[0] * length for i in range(length)]

index = sorted(connections.keys(), key=lambda k: len(connections[k]))[0]
used = set(index)
i = (0, 0)
changes = ((0, 1), (1, 0), (0, -1), (-1, 0))
last_corner = 0
c = changes[last_corner]
while True:
    used.add(index)
    mat[i[0]][i[1]] = index
    next = -1
    for n in connections[index]:
        if len(connections[n]) < 4 and n not in used:
            next = n
            break

    index = next
    i = (i[0] + c[0], i[1] + c[1])

    if i == (0, 0):
        break
    if len(connections[index]) < 3:
        last_corner += 1
        c = changes[last_corner]



def get_neighbors(i, mat):
    ch = ((0,-1),(0,1),(1,0),(-1,0))
    return [(i[0]+c[0], i[1]+c[1]) for c in ch if i[0]+c[0] < len(mat) and i[0]+c[0]>-1 and i[1]+c[1] < len(mat[0]) and i[1]+c[1] > -1]

mat = [[0] * length for i in range(length)]
index = sorted(connections.keys(), key=lambda k: len(connections[k]))[3]
i = (0, 0)
used = set()
used.add(index)
last_corner = 0
c = changes[last_corner]
while len(used) < len(connections):
    used.add(index)
    mat[i[0]][i[1]] = index
    nexti =(i[0] + c[0], i[1] + c[1])
    next = -1
    for n in connections[index]:
        if n not in used and len(connections[n]) < 4:
            next = n
            break
        if n not in used and len([0 for c in connections[n] if c in used]) > 1:
            che = False
            for ch in get_neighbors(nexti, mat):
                if mat[ch[0]][ch[1]] in connections[n] and ch != i:
                    che = True
            if not che:
                continue
            next = n
    if next == -1:
        break
    index = next
    i = nexti
    if len(mat)<=(i[0]+c[0]) or len(mat[0]) <= (i[1]+c[1]) or mat[i[0] + c[0]][i[1] + c[1]] != 0:
        last_corner += 1
        last_corner %= 4
        c = changes[last_corner]


print(mat[i[0]][i[1]])

ers = 0
for row in mat:
    for i,num in enumerate(row[:-1]):
        if row[i+1] not in connections[num]:
            ers+=1
#print(mat[len(mat)//2][len(mat[0])//2])

indexes = [(47,30),(29,59),(56,35)]
diff1 = (0,0)
diff2 = (0,0)
diff3 = (0,0)
for i,l in enumerate(mat):
    if '1' in l:
        diff1 = (indexes[0][0]-i, indexes[0][1]-l.index('1'))
    if '2' in l:
        diff2 = (indexes[1][0]-i, indexes[1][1]-l.index('2'))

if diff1 != diff2:
    mat = [list(r) for r in zip(*mat)]

diff = None
for i,l in enumerate(mat):
    if '2' in l:
        diff = (indexes[1][0]-i, indexes[1][1]-l.index('2'))
    if '2026' in l and diff:
        print(f'{i+diff[0]},{l.index('2026')+diff[1]}')

