import numpy as np

MOD = 998244353
N, K = map(int, input().split())
S = [input().strip() for _ in range(K)]
states = sorted({s[:i] for s in S for i in range(len(s))} | {""})
index = {s: i for i, s in enumerate(states)}
n = len(states)
M = np.zeros((n, n), dtype=np.int64)
for s in states:
    for c in "abcdefghijklmnopqrstuvwxyz":
        t = s + c
        if any(t.endswith(x) for x in S):
            continue
        while t not in index:  # 先頭を削って、状態にあるものを探す
            t = t[1:]
        M[index[s], index[t]] += 1


def times(A, B):
    high, low = A >> 15, A & 32767
    return ((high @ B % MOD << 15) + low @ B) % MOD


now = np.zeros((1, n), dtype=np.int64)
now[0, index[""]] = 1
while N:
    if N & 1:
        now = times(now, M)
    M = times(M, M)
    N >>= 1
print(int(now.sum() % MOD))
