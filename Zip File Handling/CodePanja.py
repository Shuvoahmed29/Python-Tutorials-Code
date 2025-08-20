"""N,n= input().split()

if N == 'N':
    for i in range(int(n)):
        print('Feliz Ano Nuevo')
else:
    for i in range(int(n)):
        print('Happy New Year')"""


"""tt = int(input())

while(tt>0):
    n, k = map(int, input().split())
    numberlist = []
    while n > 0:
        r = n % k
        p = str(r) if r < 10 else chr(55 + r)
        numberlist.append(p)
        n //= k
    answer = "".join(reversed(numberlist))
    print(answer)
    tt-=1"""


"""tt = int(input())
p = 1
while(tt>0):
    n = int(input())
    if n%11 == 0: print(f"Case {p}: Yes")
    else: print(f"Case {p}: No")
    p+=1
    tt-=1"""

# print("Yes,We promise that we will bring back our glory days")


"""def Solve(a):
    result = []
    for n, items in a:
        sp = [i for i, x in enumerate(items) if x == 2]
        if len(sp) == 0 or len(sp) == 1: result.append(len(sp))
        else:
            ways = 1
            for i in range(1, len(sp)):
                diff = sp[i] - sp[i - 1]
                ways = (ways * diff) % 998244353
            result.append(ways)
    return result

tt = int(input())
a = []
while(tt>0):
    n = int(input())
    items = list(map(int, input().split()))
    a.append((n, items))
    tt-=1
results = Solve(a)
for i in results:
    print(i)"""



"""tt = int(input())
while tt > 0:
    w1 = input().strip()
    w2 = input().strip()
    k = int(input())
    mod = 10 ** k
    last1 = int(w1[-k:]) if len(w1) >= k else int(w1)
    last2 = int(w2[-k:]) if len(w2) >= k else int(w2)
    ans = (last1 * last2) % mod
    print(f"{ans:0{k}d}")
    tt -= 1"""



"""import math
def solve(fisrt, last):
    if fisrt % 2 == 0:
        first_odd = fisrt + 1
    else:
        first_odd = fisrt
    
    if last % 2 == 0:
        last_odd = last - 1
    else:
        last_odd = last
    
    if first_odd > last or last_odd < fisrt:
        return -1, -1
    
    if math.gcd(first_odd, last_odd) == 1:
        return first_odd, last_odd
    
    if last_odd - 2 >= fisrt and math.gcd(first_odd, last_odd - 2) == 1:
        return first_odd, last_odd - 2
    
    return -1, -1


tt = int(input())
while tt>0:
    l, r = map(int, input().split())
    x, y = solve(l, r)
    print(x, y)
    tt -= 1"""



"""import math
from collections import defaultdict

def solve(n, flowers):
    e = defaultdict(int)
    for ai, bi, ci in flowers:
        mid_day = (ai + bi) // 2
        
        e[ai] += ci
        
        e[mid_day] -= ci
        e[mid_day] += ci // 2

        e[bi] -= ci // 2
    cb = 0
    maxb = 0
    best_day = -1
    for day in sorted(e.keys()):
        cb += e[day]
        if cb > maxb:
            maxb = cb
            best_day = day
    return best_day

n = int(input())
flowers = []
for i in range(n):
    ai, bi, ci = map(int, input().split())
    flowers.append((ai, bi, ci))
print(solve(n, flowers), end="")"""





# 1,2,3,4,5,6,9,10
# 11,12,13,14,15,16,19,20





















