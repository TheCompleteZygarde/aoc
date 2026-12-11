with open("input_day5.txt", "r") as file:
    data = file.read().strip().split(' ')
print(data)

# solving without functional programming
app=set()
mul=set()
div=set()
rep=set()
oct=False
bksp=False
for f in data:
    if f[1]=='*':
        mul.add(f[2:-1])
        continue
    if f[1]=='/':
        div.add(f[2:-1])
        continue
    if f[2]=='-':
        rep.add((f[1], f[-2]))
        continue
    if f[1]=='b':
        bksp=True
        continue
    if f[1]=='o':
        oct=True
        continue

queue=[('app',app), ('mul',mul), ('div',div), ('rep',rep), ('oct') if oct else None, ('bksp') if bksp else None]
print(queue)
