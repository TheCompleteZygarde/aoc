data=map(int,open("input_day1.txt"))
top={}
for i in data:top[i]=top[i]+1if i in top else 1
l=list(top.items())
l.sort(key=lambda x:x[1],reverse=True)
m=1
[m:=m*n[0]for n in l[:3]]
print(m)
p=1
[p:=p*n[0]for n in l[-3:]]
print(p)

#Golfed
import collections as c,math as m
l=[n[0]for n in c.Counter(map(int,open("input_day1.txt"))).most_common()]
print(m.prod(l[:3]),m.prod(l[-3:]))
