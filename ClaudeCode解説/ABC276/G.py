import numpy as np

MOD = 998244353


def running_product(x):  # 長さ s*s の配列の、先頭からの積（mod）
    s = int(len(x) ** 0.5)
    x = x.reshape(s, s)
    for j in range(1, s):  # 行の中で
        x[:, j] = x[:, j] * x[:, j - 1] % MOD
    for i in range(1, s):  # 前の行までの積を掛ける
        x[i] = x[i] * x[i - 1, -1] % MOD
    return x.ravel()


N, M = map(int, input().split())
rest = M - (N - 1)
if rest < 0:
    print(0)
else:
    top = max(N, rest // 3 + N) + 1
    s = int(top**0.5) + 2
    x = np.arange(s * s, dtype=np.int64)
    x[0] = 1
    fact = running_product(x)
    # 1 ÷ 階乗：一番上の逆元に、大きい数から順に掛けていく
    x = np.arange(s * s, 0, -1, dtype=np.int64)
    x[0] = pow(int(fact[-1]), MOD - 2, MOD)
    inv = running_product(x)[::-1]

    ans = 0
    for r in range(3):
        t = np.arange(min(N - 1, rest - r) + 1)
        if len(t) == 0:
            continue
        K = (rest - r - t) // 3
        ways = inv[t] * inv[N - 1 - t] % MOD
        ways = ways * (fact[K + N] * inv[K] % MOD) % MOD
        ans += int(ways.sum() % MOD)
    # t や K によらない部分は最後に掛ける
    print(ans * int(fact[N - 1]) % MOD * int(inv[N]) % MOD)
