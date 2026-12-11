import math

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

# print(connections)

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


# for y in mat:
#    print(y)


mat = [[0] * length for i in range(length)]
index = sorted(connections.keys(), key=lambda k: len(connections[k]))[0]
print(len(connections[index]))
i = (0, 0)
used = set()
used.add(index)
last_corner = 0
c = changes[last_corner]
while len(used) < len(connections):
    used.add(index)
    mat[i[0]][i[1]] = index
    next = -1
    for n in connections[index]:
        if n not in used and len(connections[n]) < 4:
            next = n
            break
        if n not in used and len([0 for c in connections[n] if c in used]) > 1:
            # for y in mat[i[0]-1:i[0]+2]:
            #    print(y[i[1]-1:i[1]+2])
            # print(connections[index])
            # print(connections[index])
            # print(n)
            next = n
    if next == -1:
        for y in mat:
            print(y)
        print("ERROR", connections[index], c)
        print(i)
        print(index)
        print(mat[i[0]][i[1]])
    index = next
    i = (i[0] + c[0], i[1] + c[1])
    # if len(connections[index])<3 or len(connections[index])>3 and len([0 for c in connections[index] if c in used])>2 or i==(1,0):
    if (
        i[0] + i[1] + 1 == length
        or i[1] >= length // 2
        and i[0] == i[1]
        or i[1] <= length // 2
        and i[0] == i[1] + 1
    ):
        last_corner += 1
        last_corner %= 4
        c = changes[last_corner]
        print("TURNING", i)
    # for y in mat:
    #    print(y)

for y in mat:
    print(y)
print(mat[i[0]][i[1]])
