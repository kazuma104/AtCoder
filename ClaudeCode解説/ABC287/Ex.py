import sys
import numpy as np

data = np.fromstring(sys.stdin.read(), dtype=np.int64, sep=" ")
N, M = int(data[0]), int(data[1])
edges = data[2:2 + 2 * M].reshape(M, 2) - 1
queries = data[3 + 2 * M:].reshape(-1, 2) - 1
words = N // 64 + 1
bits = np.zeros((N, words * 64), dtype=np.uint8)
bits[edges[:, 0], edges[:, 1]] = 1
bits[np.arange(N), np.arange(N)] = 1
# 64 個ずつ 1 つの整数にまとめる
reach = np.packbits(bits, axis=1, bitorder="little").view(np.uint64)


def connected(i, j):  # i から j へ行けるか（配列で）
    return (reach[i, j // 64] >> (j % 64).astype(np.uint64)) & np.uint64(1) == 1


s, t = queries[:, 0], queries[:, 1]
ends = np.maximum(s, t) + 1
ans = np.where(connected(s, t), ends, -1)
rest = np.nonzero(ans < 0)[0]
everyone = np.arange(N)
for k in range(N):
    rows = connected(everyone, np.full(N, k))
    reach[rows] |= reach[k]
    if len(rest):
        ok = connected(s[rest], t[rest])
        done = rest[ok]
        ans[done] = np.maximum(ends[done], k + 1)
        rest = rest[~ok]
print("\n".join(map(str, ans.tolist())))
