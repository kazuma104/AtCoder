from math import gcd

N = int(input())
A = list(map(int, input().split()))
MOD = 10**9 + 7

L = 1
for a in A:
    L = L // gcd(L, a) * a

L %= MOD
print(sum(L * pow(a, MOD - 2, MOD) for a in A) % MOD)
