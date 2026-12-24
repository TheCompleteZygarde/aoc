with open("test_day12.txt", "r") as file:
    data = [l.strip() for l in file]


def get_dists(room):
    middle = len(room) // 2
    starts = [
        (0, middle),
        (middle, len(room) - 1),
        (len(room[0]) - 1, middle),
        (middle, 0),
    ]
    dists = []
    for i, a in enumerate(starts):
        for b in starts[i + 1 :]:
            dist = bfs(room, a, b)
            if dist:
                dists.append(dist)
    return dists


def get_neighbors(section, pos):
    ret = []
    for y, x in [(-1, 0), (0, 1), (1, 0), (0, -1)]:
        if (
            pos[0] + y >= 0
            and pos[1] + x >= 0
            and pos[0] + y < len(section)
            and pos[1] + x < len(section[0])
            and section[pos[0] + y][pos[1] + x] != "#"
        ):
            # for l in section:
            #    print(l)
            # print(pos, (y, x))
            ret.append((y + pos[0], x + pos[1]))
    return ret


def bfs(room, start, end):
    open_nodes = [start]
    paths = {start: []}
    visited = {start}
    while open_nodes:
        # print(visited)
        current = open_nodes.pop()
        if current == end:
            # print(len(paths[current]) + 1)
            return (start, end, len(paths[current]) + 1)
        for n in get_neighbors(room, current):
            if n not in visited:
                open_nodes.append(n)
                visited.add(n)
                paths[n] = paths[current] + [n]


def should_combine(size, dir, a, b):
    con1 = dir[0] == 0 and a[0] == b[0] and a[1] != b[1] and (dir[1] + 1) // 2 * a[1]
    # if con1:
    # print((dir[1] + 1) // 2 * a[1], size, a, b)
    con2 = dir[1] == 0 and a[1] == b[1] and a[0] != b[0] and (dir[0] + 1) // 2 * a[0]
    # if con2:
    #    print("Yes")
    # print("True" if con1 or con2 else "False")
    return con1 or con2


def combine(size, dir, dists_a, dists_b):
    dists = []
    if not dists_a:
        for d in dists_b:
            diff0 = (dir[0] + 1) // 2 * size
            diff1 = (dir[1] + 1) // 2 * size
            b = (
                (d[0][0] + diff0, d[0][1] + diff1),
                (d[1][0] + diff0, d[1][1] + diff1),
                d[2],
            )
            if (
                abs(b[0][0] - diff0) % 5 != 1
                and abs(b[1][0] - diff0)
                and abs(b[0][1] - diff1)
                and abs(b[1][1] - diff1)
            ):
                print(diff0, diff1, b)
                dists.append(b)
        return dists
    if not dists_b:
        for a in dists_a:
            diff0 = (dir[0] + 1) // 2 * size
            diff1 = (dir[1] + 1) // 2 * size
            if (
                abs(a[0][0] - diff0) % 5 != 1
                and abs(a[1][0] - diff0) % 5 != 1
                and abs(a[0][1] - diff1) % 5 != 1
                and abs(a[1][1] - diff1) % 5 != 1
            ):
                print(diff0, diff1, a)
                dists.append(a)
        return dists

    for a in dists_a:
        for b in dists_b:
            # print(a, b)
            diff0 = (dir[0] + 1) // 2 * size
            diff1 = (dir[1] + 1) // 2 * size
            new_b = (
                (b[0][0] + diff0, b[0][1] + diff1),
                (b[1][0] + diff0, b[1][1] + diff1),
                b[2],
            )
            # print(diff0, diff1, size)
            if should_combine(size, dir, a[0], b[0]):
                # print(1)
                dists.append((a[1], new_b[1], a[2] + b[2] + 1))
            elif should_combine(size, dir, a[1], b[0]):
                # print(2)
                dists.append((a[0], new_b[1], a[2] + b[2] + 1))
            elif should_combine(size, dir, a[0], b[1]):
                # print(3)
                dists.append((a[1], new_b[0], a[2] + b[2] + 1))
            elif should_combine(size, dir, a[1], b[1]):
                # print(4)
                dists.append((a[0], new_b[0], a[2] + b[2] + 1))
            elif (
                abs(a[0][0] - diff0) % 5 != 1
                and abs(a[1][0] - diff0) % 5 != 1
                and abs(a[0][1] - diff1) % 5 != 1
                and abs(a[1][1] - diff1) % 5 != 1
                and abs(new_b[0][0] - diff0) % 5 != 1
                and abs(new_b[1][0] - diff0) % 5 != 1
                and abs(new_b[0][1] - diff1) % 5 != 1
                and abs(new_b[1][1] - diff1) % 5 != 1
            ):
                print(diff0, diff1, a, new_b)
                # print(5)
                dists.append(a)
                dists.append(new_b)
        # else:
        #    print(diff0, diff1, a, new_b)

    if not dists:
        print("FAIL", dists, dists_a, dists_b)
    # print(dists)
    print("Combined:")
    print(dists_a)
    print(dists_b)
    print("into")
    print(dists)
    return dists


def expand(rooms, room, depth):
    # print("working on room", room)
    if depth == 0:
        return rooms[room][1]
    d = []
    for l in rooms[room][0]:
        print(l)
        dists = []
        for c in l:
            new_val = expand(rooms, c, depth - 1)
            dists.append(new_val)
            # print(dists)
        d.append(dists)
    d2 = []
    for y, r in enumerate(d[:-1:2]):
        for x, c in enumerate(r[:-1:2]):
            # print(c, d[y][x + 1])
            print(f"combining room {c} and room {d[y][x + 1]}")
            uni = combine(len(rooms["T"][0]) * (depth), (0, 1), c, d[y][x + 1])
            print(f"combining room {d[y + 1][x]} and room {d[y + 1][x + 1]}")
            uni2 = combine(
                len(rooms["T"][0]) * (depth), (0, 1), d[y + 1][x], d[y + 1][x + 1]
            )
            print(f"combining room {uni} and room {uni2}")
            uni = combine(len(rooms["T"][0]) * (depth), (1, 0), uni, uni2)
            print(uni)
            if uni:
                print(uni)
                d2 += uni
    # print(d2)
    print()
    return d2


def shortest_path(paths, start, end):
    print(end)
    for path in paths:
        if (path[0][1] == start and path[1][1] == end) or (
            path[1][1] == start and path[0][1] == end
        ):
            print(path)


rooms = {}
curr_name = ""
curr_room1 = []
curr_room2 = []
recursive = False
for l in data:
    if "Room" in l:
        if curr_name:
            rooms[curr_name] = (curr_room1, get_dists(curr_room2))
            curr_room1 = []
            curr_room2 = []
        curr_name = l[-3]
        continue
    if not l:
        recursive = not recursive
        continue
    if recursive:
        curr_room1.append(l)
    else:
        curr_room2.append(l)
rooms[curr_name] = (curr_room1, get_dists(curr_room2))

print(rooms)
for room in rooms:
    print(room)
    for l in rooms[room][1]:
        print(l)
    print()

# print(combine(5, (0, 1), rooms["T"][1], rooms["2"][1]))

paths = expand(rooms, "T", 1)
for path in paths:
    # print(path)
    pass
print()
shortest_path(paths, 0, len(rooms["T"][0]) ** (1 + 1) - 1)
