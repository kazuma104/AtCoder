import sys
import numpy as np

MOD = 998244353
S, X, Y = sys.stdin.read().split()
n, m = len(X), len(Y)
# ビット 0 〜 n-1 が X の進み具合、n 〜 n+m-1 が Y の進み具合
target = [0] * (n + m)
for i in range(n):
    target[i] = 1 << (i + 1) if i + 1 < n else 1 | 1 << n
for j in range(m):
    target[n + j] = 1 << (n + j + 1) if j + 1 < m else 1

word = X + Y
number = {1 | 1 << n: 0}
states = [1 | 1 << n]
go = [[], []]
for s in states:
    for c in "01":
        t = 0
        for i in range(n + m):
            if s >> i & 1 and (word[i] == c or word[i] == "?"):
                t |= target[i]
        if t not in number:
            number[t] = len(states)
            states.append(t)
        go[int(c)].append(number[t])
go = [np.array(g) for g in go]
size = len(states)
dp = np.zeros(size, dtype=np.int64)
dp[0] = 1
for c in S:
    new = np.zeros(size)
    if c != "1":
        new += np.bincount(go[0], dp, size)
    if c != "0":
        new += np.bincount(go[1], dp, size)
    dp = new.astype(np.int64) % MOD
print(sum(int(x) for x, s in zip(dp, states) if s & 1) % MOD)
