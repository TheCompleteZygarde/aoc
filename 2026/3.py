with open("input_day3.txt", "r") as file:
    data = file.readlines()

p = 0
for y, l in enumerate(data):
    for x, c in enumerate(l):
        if c != "#":
            continue
        for xi, n in enumerate(l[x:]):
            if n != "#" or xi == 0:
                continue
            if y + xi >= len(data):
                continue
            if data[y + xi][x] == "#" and data[y + xi][x + xi] == "#":
                p += 1
print(p)


p = 0
for y, l in enumerate(data):
    for x, c in enumerate(l):
        if c != "#":
            continue
        for yi, li in enumerate(data[y:]):
            for xi, n in enumerate(li[x:]):
                if n != "#" or xi == 0:
                    continue
                if y + xi + yi >= len(data) or yi > x:
                    continue
                if (
                    data[y + xi][x - yi] == "#"
                    and data[y + xi + yi][x + xi - yi] == "#"
                ):
                    p += 1
print(p)
