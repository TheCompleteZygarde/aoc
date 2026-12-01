data=map(int,open("input_day1.txt"))
top={}
for i in data:top[i]=top[i]+1if i in top else 1
l=list(top.items())
l.sort(key=lambda x:x[1])
m=1
for n in l[-3:]:m*=n[0]
print(m)
p=1
for n in l[:3]:p*=n[0]
print(p)

#Golfed
import collections as c,math
l=[n[0]for n in c.Counter(map(int,open("input_day1.txt"))).most_common()]
print((p:=math.prod)(l[:3]),p(l[-3:]))
