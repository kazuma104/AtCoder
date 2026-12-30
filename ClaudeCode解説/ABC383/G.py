import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, K = int(data[0]), int(data[1])
m = 0
while N >> m > 100:
    m += 1
blocks = 1 << m
s = -(-N // blocks)  # 1 つの区間の長さ
A = np.full(blocks * s, -10**15, dtype=np.int64)
A[:N] = data[2:]
total = np.concatenate((np.zeros(1, dtype=np.int64), np.cumsum(np.maximum(A, -10**15))))
W = total[K:] - total[:-K]  # W[i] = マス i から始まるタイルの値
R = range(K) if m > 0 else range(1)

# F[a][b] は 2 次元の配列。行が区間、列が「何枚目での増え方」
F = [[None] * K for _ in range(K)]
start = np.arange(blocks) * s
for a in R:
    NONE = -(4 * 10**18)
    top = s // K
    dp = [np.full((blocks, top + 1), NONE, dtype=np.int64) for _ in range(s + 1)]
    for j in range(a, s + 1):
        if j > a:
            dp[j] = dp[j - 1].copy()
        dp[j][:, 0] = 0
        if j - K >= a:
            n = (j - K - a) // K + 1  # 前の列で使える個数
            value = dp[j - K][:, :n] + W[start + j - K][:, None]
            dp[j][:, 1:n + 1] = np.maximum(dp[j][:, 1:n + 1], value)
    for b in R:
        n = (s - a - b) // K
        F[a][b] = np.diff(dp[s - b][:, :n + 1], axis=1)

while blocks > 1:
    blocks //= 2
    middle = (2 * np.arange(blocks) + 1) * s  # 左右の境目
    R = range(K) if blocks > 1 else range(1)
    new = [[None] * K for _ in range(K)]
    for a in R:
        for b in R:
            n = (2 * s - a - b) // K
            best = np.full((blocks, n + 1), -(4 * 10**18), dtype=np.int64)
            for c in range(K):
                left, right = F[a][c][0::2], F[(K - c) % K][b][1::2]
                both = np.concatenate((left, right), axis=1)
                both = np.sort(-both, axis=1, kind="stable")
                value = np.zeros((blocks, both.shape[1] + 1), dtype=np.int64)
                np.cumsum(-both, axis=1, out=value[:, 1:])
                shift = 0
                if c > 0:
                    value += W[middle - c][:, None]
                    shift = 1
                part = best[:, shift:shift + value.shape[1]]
                np.maximum(part, value, out=part)
            new[a][b] = np.diff(best, axis=1)
    F = new
    s *= 2
print(*np.cumsum(F[0][0][0])[:N // K].tolist())
