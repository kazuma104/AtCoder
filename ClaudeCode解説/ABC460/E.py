from math import gcd

MOD = 998244353
for _ in range(int(input())):
    N, M = map(int, input().split())
    ans = 0
    for L in range(1, len(str(N)) + 1):
        y = min(N, 10**L - 1) - 10 ** (L - 1) + 1
        x = N // (M // gcd(10**L - 1, M))
        ans += x * y
    print(ans % MOD)
