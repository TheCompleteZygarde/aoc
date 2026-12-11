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
    elif f[1]=='/':
        div.add(f[2:-1])
        continue
    elif f[2]=='-':
        rep.add((f[1], f[-2]))
        continue
    elif f[1]=='b':
        bksp=True
        continue
    elif f[1]=='o':
        oct=True
        continue
    else:
        app.add(f[1:-1])

funcs = set()
for a in app:
    funcs.add(('app',a))
for a in mul:
    funcs.add(('mul',a))
for a in div:
    funcs.add(('div',a))
for a in rep:
    funcs.add(('rep',a))
if oct:
    funcs.add('oct')
if bksp:
    funcs.add('bksp')

queue=[('app',app), ('mul',mul), ('div',div), ('rep',rep), ('oct') if oct else None, ('bksp') if bksp else None]
print(funcs)

for f1 in funcs:
    for f2 in funcs:
        for f3 in funcs:
            pass

