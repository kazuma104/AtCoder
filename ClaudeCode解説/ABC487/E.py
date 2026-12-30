from math import gcd

MOD = 998244353


def period(n):  # 10^L を n で割った余りが 1 になる最小の L（なければ 0）
    if gcd(n, 10) > 1:
        return 0
    L, x = 1, 10 % n
    while x != 1:
        x = x * 10 % n
        L += 1
    return L


A, B, K = map(int, input().split())
a, b = period(A), period(B)
if a == 0:
    print(-1)
else:
    m = b // gcd(a, b)
    if b == 0:
        t = K
    elif m == 1:
        t = 0
    else:
        t = K + (K - 1) // (m - 1)
    print((pow(10, a * t, MOD) - 1) % MOD if t else -1)
