N = int(input())
P = list(map(int, input().split()))
Q = list(map(int, input().split()))
MOD = 10**9 + 7

fact = [1] * (2 * N + 1)
for i in range(1, 2 * N + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [pow(f, MOD - 2, MOD) for f in fact]


def comb(n, r):
    return fact[n] * inv[r] % MOD * inv[n - r] % MOD


def cycle(n):
    if n == 1:
        return [1, 1]
    result = []
    for k in range(n + 1):
        # 2n / (2n-k) × C(2n-k, k)
        result.append(2 * n * pow(2 * n - k, MOD - 2, MOD) * comb(2 * n - k, k) % MOD)
    return result


to = dict(zip(P, Q))
bad = [1]
seen = set()
for start in P:
    n = 0
    v = start
    while v not in seen:  # 輪を1周する
        seen.add(v)
        v = to[v]
        n += 1
    if n > 0:
        c = cycle(n)
        new = [0] * (len(bad) + n)
        for i, x in enumerate(bad):
            for j, y in enumerate(c):
                new[i + j] = (new[i + j] + x * y) % MOD
        bad = new

print(sum((-1)**k * b * fact[N - k] for k, b in enumerate(bad)) % MOD)
