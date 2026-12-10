with open("test_day10.txt", "r") as file:
    data = [l.strip() for l in file]

sections = []
last = 0
for i in range(len(data)):
    if data[i] == "":
        sections.append(data[last:i])
        last = i + 1
sections.append(data[last:])


def get_neighbors(section, pos):
    ret = []
    for y, x in [(-1, 0), (0, 1), (1, 0), (0, -1)]:
        if section[pos[0] + y][pos[1] + x] != "#":
            ret.append((y + pos[0], x + pos[1]))
    return ret


results = []
for section in sections:
    robots = [(1, x) for x, c in enumerate(section[1]) if c == "@"]
    lens = []
    for robot in robots:
        open_nodes = [robot]
        paths = {robot: []}
        visited = {robot}
        while open_nodes:
            current = open_nodes.pop()
            if section[current[0]][current[1]] == "S":
                lens.append(len(paths[current]))
                break
            for n in get_neighbors(section, current):
                if n not in visited:
                    open_nodes.append(n)
                    visited.add(n)
                    paths[n] = paths[current] + [n]

    results.append(sum(lens))
res = 1
for i in results:
    res *= i
print(res)


def move_robots(section, robots, move):
    return tuple(
        (x + move[0], y + move[1])
        if section[x + move[0]][y + move[1]] != "#"
        else (x, y)
        for (x, y) in robots
    )


def validate(section, robots):
    return all(section[y][x] == "S" for (y, x) in robots)


results = []
for section in sections:
    robots = tuple((1, x) for x, c in enumerate(section[1]) if c == "@")
    open_nodes = [robots]
    paths = {robots: []}
    visited = {robots}
    while open_nodes:
        current = open_nodes.pop()
        if validate(section, robots):
            results.append(len(paths[current]))
            break
        for move in [(-1, 0), (0, 1), (1, 0), (0, -1)]:
            n = move_robots(section, current, move)
            print(current, n, move)
            if n not in visited:
                open_nodes.append(n)
                visited.add(n)
                paths[n] = paths[current] + [move]
    print(len(open_nodes))

res = 1
for i in results:
    res *= i
print(res)
