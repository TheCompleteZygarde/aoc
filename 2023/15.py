with open("input_day15.txt","r") as file:data=file.read().strip()
def f(l,a):
    try:return l.index([i for i in l if a==i[:-2]][0])
    except:return -1
p=0
l=[[] for i in range(256)]
for a in data.split(','):
    b,h=0,0
    for c in a:
        if c in'=-':h=b
        b=((b+ord(c))*17)%256
    p+=b
    if'='in a:
        if f(l[h],a[:-2])!=-1:
            l[h][f(l[h],a[:-2])]=a
        else:
            l[h]+=[a]
    elif f(l[h],a[:-1])!=-1:
        l[h].remove(l[h][f(l[h],a[:-1])])
print(p)
p=sum((a.index(b)+1)*(l.index(a)+1)*int(b[-1])for a in l for b in a)
print(p)
