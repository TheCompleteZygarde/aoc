with open("input_day8.txt", "r") as file:
    data = file.readlines()

seed = data[0].strip()[6:]
start = int(data[1].strip()[16:])
start2 = int(data[1].strip()[16:]) + 100000000000000
length = int(data[2].strip()[17:])
i = 0
print(seed[i::-1])
seed = seed[1:] + seed[0]
while i < start2:
    i += 1
    seed = seed[i:] + seed[i + 2 :: -1]
    if i == start:
        print(seed[:length])
print(seed[:length])
