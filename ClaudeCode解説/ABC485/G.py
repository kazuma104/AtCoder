import sys
import numpy as np


def main():
    data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
    N = int(data[0])
    A = np.unique(data[1:], return_inverse=True)[1].astype(np.int32)
    ans = 0
    LIMIT = min(500, N // 2)
    c = np.zeros(N + 1, dtype=np.int32)
    for d in range(1, LIMIT + 1):
        n = N - d
        np.cumsum(A[d:] != A[:n], out=c[1:n + 1])
        ans += int(np.count_nonzero(c[d:n + 1] - c[:n + 1 - d] == 1))
    if N // 2 <= LIMIT:
        print(ans)
        return

    rng = np.random.default_rng()
    value = rng.integers(0, 1 << 63, N, dtype=np.uint64)  # 値ごとの乱数
    K = N.bit_length()
    factors = rng.integers(0, 1 << 62, K, dtype=np.uint64) * np.uint64(2) + np.uint64(1)

    def build(x):  # tables[k][i] = i から 2^k 個のハッシュ（はみ出すなら乱数）
        tables = []
        h = value[x]
        for k in range(K):
            full = rng.integers(0, 1 << 63, N + 3, dtype=np.uint64)
            full[:len(h)] = h
            tables.append(full)
            w = 1 << k
            if len(h) <= w:
                break
            h = (h[:-w] ^ (h[:-w] >> np.uint64(29))) * factors[k] + h[w:]
        return tables

    def same(tables, i, j):  # i からと j からが、何個同じか
        result = np.empty(len(i), dtype=np.int64)
        for s in range(0, len(i), 1 << 14):  # 少しずつ計算すると、メモリの出し入れが速い
            x, y = i[s:s + (1 << 14)].copy(), j[s:s + (1 << 14)].copy()
            for k in range(len(tables) - 1, -1, -1):
                step = (tables[k][x] == tables[k][y]).astype(np.int64) << k
                x += step
                y += step
            result[s:s + (1 << 14)] = x - i[s:s + (1 << 14)]
        return result

    ds = np.arange(LIMIT + 1, N // 2 + 1)
    times = (N - ds - 1) // ds + 1  # 目印の個数
    d = np.repeat(ds, times)
    first = np.repeat(np.cumsum(times) - times, times)
    p = (np.arange(len(d)) - first) * d
    right = build(A)
    left = build(A[::-1])
    f1 = p + same(right, p, p + d)
    f2 = np.minimum(f1 + 1, N - d)
    f2 = f2 + same(right, f2, f2 + d)
    # 逆にした列では、場所 i は N - 1 - i
    i = N - p - d
    g1 = p - 1 - same(left, i, i + d)
    i = np.minimum(N - g1 - d, N - d)
    g2 = N - 1 - (i + same(left, i, i + d)) - d
    g2 = np.where(g1 < 0, -1, g2)
    low = np.maximum(np.maximum(g1 + 1, p - d + 1), f1 - d + 1)
    high = np.minimum(p, f2 - d)
    ans += int(np.maximum(high - low + 1, 0).sum())
    low = np.maximum(g2 + 1, p - d + 1)
    high = np.minimum(g1, f1 - d)
    ans += int(np.maximum(high - low + 1, 0).sum())
    print(ans)


main()
