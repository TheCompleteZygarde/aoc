with open("input_day8.txt", "r") as file:
    data = file.readlines()

seed = data[0].strip()[6:]
start = int(data[1].strip()[16:])
start2 = int(data[1].strip()[16:]) + 100000000000000
length = int(data[2].strip()[17:])
i = 0
# print(seed[i::-1])
seed = seed[1:] + seed[0]
while i < start2:
    i += 1
    seed = seed[i:] + seed[i + 2 :: -1]
    if i == start:
        print(seed[:length])
        break
print(seed[:length])

seed = data[0].strip()[6:]
seed = seed[1:] + seed[0]
prev = "0"
i = 0
while i < start2:
    i += 1
    n = ""  # TODO:find what 2 chars fits
    string = n + prev[:-1]
    prev = string
    seed = seed[i:] + string
    if i + len(seed) >= start2 + length:
        print(seed[start2 - i : start2 - i + length])
        break
