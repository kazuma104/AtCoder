from math import gcd

N = int(input())
A = list(map(int, input().split()))
g = 0
for a in A:
    g = gcd(g, a)
ans = 0
for a in A:
    a //= g
    for p in (2, 3):
        while a % p == 0:
            a //= p
            ans += 1
    if a != 1:
        ans = -1
        break
print(ans)
