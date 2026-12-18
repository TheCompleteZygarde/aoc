import copy

with open("input_day5.txt", "r") as file:
    data = file.read().strip().split(" ")

log = ""

def app(num,val):
    return val if num=='0' else num+val

def mul(num, val):
    return str(int(num)*int(val))

def div(num, val):
    return str(int(num)//int(val))

def rep(num, val,res):
    return ''.join(c if c!=val else res for c in num)

def bksp(num):
    return '0' if len(num)<2 else num[:-1]


def octal(num):
    return oct(int(num))[2:]


def make_lambda(f, val, res=None):
    return lambda v: f(v, val, res) if res else f(v, val)


funcs=[]
for f in data:
    if f[1]=='*':
        funcs.append(make_lambda(mul,str(f[2])))
        continue
    if f[1]=='/':
        funcs.append(make_lambda(div,f[2]))
        continue
    if f[2]=='-':
        funcs.append(make_lambda(rep,str(f[1]),str(f[-2])))
        continue
    if f[1] == "b":
        funcs.append(bksp)
        continue
    if f[1] == "o":
        funcs.append(octal)
        continue
    funcs.append(make_lambda(app,''.join(f[1])))
p=0
nums = set()
for f1 in funcs:
    for f2 in funcs:
        for f3 in funcs:
            n = f1(f2(f3("0")))
            if n not in nums:
                p += int(n)
                nums.add(n)
print(p)

def get_new_nums(num):
    nums = []
    for f in funcs:
        nums.append(f(num))
    return nums


p=0
nums = {'0'}
queue = get_new_nums('0')
while queue:
    num = queue.pop()
    new_nums = get_new_nums(num)
    for new_num in new_nums:
        if not new_num in nums and len(new_num) <=4:
            nums.add(new_num)
            p+=int(new_num)
            queue.append(new_num)

print(p)
