import copy

with open("input_day5.txt", "r") as file:
    data = file.read().strip().split(" ")

log = ""


def app(num, val):
    global log
    log += f"[{val}]"
    if num == "0":
        return val
    return num + val


def mul(num, val):
    global log
    log += f"[*{val}]"
    try:
        return str(int(num) * int(val))
    except:
        print(num, val)


def div(num, val):
    global log
    log += f"[/{val}]"
    return str(int(num) // int(val))


def rep(num, val, res):
    global log
    log += f"[{val}->{res}]"
    return "".join(c if c != val else res for c in num)


def bksp(num):
    global log
    log += "[bksp]"
    if len(num) < 2:
        return "0"
    return num[:-1]


def octal(num):
    global log
    log += "[oct]"
    return oct(int(num))[2:]


def make_lambda(f, val, res=None):
    return lambda v: f(v, val, res) if res else f(v, val)


funcs = []
i = 0
for f in data:
    i += 1
    if f[1] == "*":
        c = f[2]
        funcs.append(make_lambda(mul, str(c)))
        continue
    if f[1] == "/":
        c1 = f[2]
        funcs.append(make_lambda(div, c1))
        continue
    if f[2] == "-":
        c3 = f[1]
        c2 = f[-2]
        funcs.append(make_lambda(rep, str(c3), str(c2)))
        continue
    if f[1] == "b":
        funcs.append(bksp)
        continue
    if f[1] == "o":
        funcs.append(octal)
        continue
    c5 = [f[1]]
    funcs.append(make_lambda(app, "".join(copy.deepcopy(c5))))
funcs.append(lambda v: v)
p = 0
log = ""
nums = set()
for f1 in funcs:
    for f2 in funcs:
        for f3 in funcs:
            n = f1(f2(f3("0")))
            if n not in nums:
                p += int(n)
                nums.add(n)
            log = ""
print(p)
