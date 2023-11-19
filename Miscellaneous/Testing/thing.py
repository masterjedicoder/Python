import itertools

def f(n):
    return ["".join(seq) for seq in itertools.product("01", repeat=n)]

def g(lst):
    return [int(i, 2) for i in lst]

def h(lst):
    return [bin(i)[2:].zfill(4) for i in lst]

def i(lst):
    return [int(i, 2) for i in lst]

def j(lst):
    return sum(lst)

def k(n):
    return j(i(h(g(f(n)))))

print(k(4))
