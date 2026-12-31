MOD = 998244353
N, K = map(int, input().split())
A = list(map(int, input().split()))


def C(n, k):
    if k < 0 or k > n:
        return 0
    up = down = 1
    for i in range(k):
        up = up * (n - i) % MOD
        down = down * (i + 1) % MOD
    return up * pow(down, -1, MOD) % MOD


square = sum(a * a for a in A)
cross = sum(A) ** 2 - square
print((square * C(N - 1, K - 1) + cross * C(N - 2, K - 2)) % MOD)
