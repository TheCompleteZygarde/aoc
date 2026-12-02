with open(0) as file:
    data = file.read().strip()

w = "roygbv"
i = 0
p = 0
for c in data:
    a = w.index(c)
    p += 6 if a == i else (a - i) % 6
    i = a
print(p)

s = "rvbgyo"
data = sorted(data, key=lambda c: s.index(c))
i = 0
p = 0
for c in data:
    a = w.index(c)
    p += 6 if a == i else (a - i) % 6
    i = a
print(p)
