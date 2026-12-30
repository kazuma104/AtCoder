import numpy as np

H, W = map(int, input().split())
MOD = 998244353
L = 1 << 18  # (W-2) * H より大きい

# x = 1 の L 乗根を全部並べる
root = pow(3, (MOD - 1) // L, MOD)
x = np.ones(1, dtype=np.int64)
step = root
while len(x) < L:  # x[i] = root^i を倍々に作る
    x = np.concatenate([x, x * pow(root, len(x), MOD) % MOD])

# 先手が左：余裕の差が d の置き方の数
ways = [0] * (2 * W)
for j in range(1, W + 1):  # 先手
    for i in range(j + 1, W + 1):  # 後手
        ways[(j - 1) - (W - i) + W] += 1
value = np.zeros(L, dtype=np.int64)
for c in reversed(ways):  # まとめて代入する（ホーナー法）
    value = (value * x + c) % MOD
# 指数を W だけ大きくしていたので、もどす（x^(-W) = x^(L-W)）
shift = x[(-W * np.arange(L)) % L]
value = value * shift % MOD


def power(a, n):
    result = np.ones_like(a)
    while n:
        if n & 1:
            result = result * a % MOD
        a = a * a % MOD
        n >>= 1
    return result


memo = {}
inv_L = pow(L, MOD - 2, MOD)


def constant(h):  # (f(x) + h)^H の x^0 の係数
    if h not in memo:
        memo[h] = int(power((value + h) % MOD, H).sum() % MOD) * inv_L % MOD
    return memo[h]


N00 = 0
for k in range(32):
    # 後手が左：間の空きが g の置き方は W-1-g 通り
    h = sum((W - 1 - g) * (-1) ** bin(g & k).count("1") for g in range(W - 1))
    N00 += constant(h)
N00 = N00 * pow(32, MOD - 2, MOD) % MOD
N0 = constant(W * (W - 1) // 2)
T = pow(W * (W - 1), H, MOD)
half = (MOD + 1) // 2
print(((T - N0) * half + N0 - N00) % MOD)
