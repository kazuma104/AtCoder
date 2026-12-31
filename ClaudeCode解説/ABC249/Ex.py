import numpy as np

N = int(input())
A = list(map(int, input().split()))
MOD = 998244353
half = (MOD + 1) // 2
inv_n = pow(N, MOD - 2, MOD)
inv = [0, 1]
for i in range(2, N + 1):
    inv.append(MOD - MOD // i * inv[MOD % i] % MOD)

f = np.zeros(N + 2, dtype=np.int64)
row = np.array([1], dtype=np.int64)  # C(a, j)
power = 1  # 1 / 2^a
for a in range(N):
    j = np.arange(a + 1)
    choose = row * power % MOD
    # 塗る色の中に、この色が入る確率
    enter = (2 * j + N - a) % MOD * half % MOD * inv_n % MOD
    up = choose * enter % MOD  # 個数が a-j+1 になる
    stay = (choose - up) % MOD  # 個数が a-j になる
    # f(a+1) 以外を全部移す（up の j=0 が f(a+1) の係数）
    total = int((up[1:] * f[a - j[1:] + 1] % MOD).sum()) + int((stay * f[a - j] % MOD).sum())
    right = int(f[a]) - a * inv_n - total
    # up[0] = (1/2^a) × (N-a) / (2N) の逆数を掛ける
    f[a + 1] = right % MOD * pow(2, a + 1, MOD) % MOD * N % MOD * inv[N - a] % MOD
    new = np.zeros(a + 2, dtype=np.int64)
    new[:-1] += row
    new[1:] += row
    row = new % MOD
    power = power * half % MOD

count = [0] * (N + 1)
for a in A:
    count[a] += 1
print((sum(int(f[c]) for c in count[1:]) - int(f[N])) % MOD)
