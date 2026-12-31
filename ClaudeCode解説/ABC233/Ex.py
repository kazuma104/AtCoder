import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N = int(data[0])
points = data[1:1 + 2 * N].reshape(N, 2)
asks = data[2 + 2 * N:].reshape(-1, 3)
SHIFT = 10**5  # v を 0 以上にするため
BITS = 18

U = points[:, 0] + points[:, 1]
V = points[:, 0] - points[:, 1] + SHIFT
order = np.argsort(U, kind="stable")
U, V = U[order], V[order]

zeros = []  # 段ごとの、先頭から何個が 0 か
borders = []
now = V
for k in range(BITS - 1, -1, -1):
    bit = now >> k & 1
    zeros.append(np.concatenate([[0], np.cumsum(1 - bit)]))
    borders.append(int(zeros[-1][-1]))
    now = np.concatenate([now[bit == 0], now[bit == 1]])


def less(l, r, value):
    # 番号 l 〜 r-1 で、v が value より小さいものの個数
    value = np.clip(value, 0, (1 << BITS) - 1)
    result = np.zeros(len(l), dtype=np.int64)
    for i, k in enumerate(range(BITS - 1, -1, -1)):
        zl, zr = zeros[i][l], zeros[i][r]
        one = (value >> k & 1) == 1
        result += np.where(one, zr - zl, 0)
        l = np.where(one, borders[i] + l - zl, zl)
        r = np.where(one, borders[i] + r - zr, zr)
    return result


qu = asks[:, 0] + asks[:, 1]
qv = asks[:, 0] - asks[:, 1] + SHIFT
K = asks[:, 2]
ng = np.full(len(K), -1, dtype=np.int64)
ok = np.full(len(K), 2 * 10**5, dtype=np.int64)
for _ in range(18):
    d = (ok + ng) // 2
    l = np.searchsorted(U, qu - d, side="left")
    r = np.searchsorted(U, qu + d, side="right")
    count = less(l, r, qv + d + 1) - less(l, r, qv - d)
    enough = (count >= K) & (d >= 0)
    ok = np.where(enough, d, ok)
    ng = np.where(enough, ng, d)
print("\n".join(map(str, ok.tolist())))
