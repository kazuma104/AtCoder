from math import comb
import numpy as np

MOD = 998244353
N, K = map(int, input().split())
A = np.array(input().split(), dtype=np.int64)
P = np.zeros(N + 1, dtype=np.int64)
P[1:] = np.cumsum(A) % MOD
powers = [np.ones(N + 1, dtype=np.int64)]
for _ in range(K):
    powers.append(powers[-1] * P % MOD)
ans = 0
for j in range(K + 1):
    before = np.cumsum(powers[j])[:-1] % MOD  # l = 0 〜 r-1 の P_l^j の合計
    s = int((powers[K - j][1:] * before % MOD).sum()) % MOD
    ans += comb(K, j) * (-1) ** j * s
print(ans % MOD)
