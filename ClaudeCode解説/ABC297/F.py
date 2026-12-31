import numpy as np

H, W, K = map(int, input().split())
MOD = 998244353
total = H * W
# C(n, K) を n = 0 〜 HW について求める
comb = [0] * (total + 1)
comb[K] = 1
inv = [0, 1] + [0] * total
for i in range(2, total + 1):
    inv[i] = MOD - MOD // i * inv[MOD % i] % MOD
for n in range(K + 1, total + 1):
    comb[n] = comb[n - 1] * n % MOD * inv[n - K] % MOD
all_ways = comb[total]
comb = np.array(comb, dtype=np.int64)

h = np.arange(1, H + 1)
w = np.arange(1, W + 1)
ways = np.zeros((H, W), dtype=np.int64)
for a, p in enumerate((1, -2, 1)):
    for b, q in enumerate((1, -2, 1)):
        area = np.outer(np.maximum(h - a, 0), np.maximum(w - b, 0))
        ways += p * q * comb[area]
ways %= MOD
places = np.outer(H - h + 1, W - w + 1)
score = np.outer(h, w)
ans = int((ways * places % MOD * score % MOD).sum() % MOD)
print(ans * pow(all_ways, MOD - 2, MOD) % MOD)
