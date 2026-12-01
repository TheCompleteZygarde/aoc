f=open("input_day1.txt","r").readlines()
s=0
for l in f:l=[c for c in l if c.isdigit()];s+=int(l[0]+l[-1])
print(s)
