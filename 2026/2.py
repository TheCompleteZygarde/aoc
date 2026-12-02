with open("input_day2.txt") as file:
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

#golfed
d=input();p=0
for c in d:p+=('roygbv'.find(c)-p%6-1)%6+1
print(p,len(d)*6-5)

#Sadly longer
d=input();i=0;print(sum([(-i-1+(i:='roygbv'.find(c)))%6+1for c in d]),len(d)*6-5)
