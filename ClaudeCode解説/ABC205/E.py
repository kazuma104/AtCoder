N, M, K = map(int, input().split())
MOD = 10**9 + 7

fact = [1] * (N + M + 1)
for i in range(1, N + M + 1):
    fact[i] = fact[i - 1] * i % MOD


def comb(n, r):
    if r < 0 or r > n:
        return 0
    return fact[n] * pow(fact[r] * fact[n - r], MOD - 2, MOD) % MOD


if N > M + K:
    print(0)
else:
    print((comb(N + M, N) - comb(N + M, M + K + 1)) % MOD)
