import numpy as np

N, M = map(int, input().split())
MOD = 998244353
# G[s][k+1] = f[s][0] + ... + f[s][k]（k = -1 のときは 0）
G = np.zeros((N + 1, N + 2), dtype=np.int32)
G[0, 1:] = 1
for s in range(1, N + 1):
    k = np.arange(1, s + 1)
    f = np.zeros(N + 2, dtype=np.int64)
    f[2:s + 2] = (G[s - k, k + 1].astype(np.int64) - G[s - k, np.maximum(k - M, 0)]) % MOD
    G[s] = np.cumsum(f) % MOD
answer = np.diff(G[N].astype(np.int64)) % MOD
print("\n".join(map(str, answer[1:].tolist())))
