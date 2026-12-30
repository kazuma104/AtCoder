import sys
input = sys.stdin.readline

N, M, K = map(int, input().split())
MOD = 998244353
degree = [0] * (N + 1)
for _ in range(M):
    u, v = map(int, input().split())
    degree[u] += 1
    degree[v] += 1
odd = sum(d % 2 for d in degree)

fact = [1] * (N + 1)
for i in range(1, N + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * (N + 1)
inv[N] = pow(fact[N], MOD - 2, MOD)
for i in range(N, 0, -1):
    inv[i - 1] = inv[i] * i % MOD


def comb(n, k):
    if k < 0 or k > n:
        return 0
    return fact[n] * inv[k] % MOD * inv[n - k] % MOD


print(sum(comb(odd, i) * comb(N - odd, K - i) for i in range(0, K + 1, 2)) % MOD)
