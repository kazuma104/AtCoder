from math import gcd

N = int(input())
ans = 1
for _ in range(N):
    T = int(input())
    ans = ans // gcd(ans, T) * T
print(ans)
