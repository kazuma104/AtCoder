import sys
import numpy as np


def inversions(rank):  # rank は 0 〜 n-1 の並べ替え
    n = len(rank)
    total = 0
    now = rank
    bits = max(1, (n - 1).bit_length())
    # 上のビットから順に、「上のビットが同じで、このビットが 1 → 0 の順」の組を数える
    for b in range(bits - 1, -1, -1):
        one = (now >> b) & 1
        group = now >> (b + 1)
        # 今は group ごとにまとまっている
        ones = np.cumsum(one)
        start = np.searchsorted(group, group)  # 自分のグループの始まり
        before = np.concatenate([[0], ones])[start]
        total += int(((ones - before) * (1 - one)).sum())
        now = now[np.argsort(now >> b, kind="stable")]
    return total


def main():
    data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
    N, K = int(data[0]), int(data[1])
    A, B, C = data[2:].reshape(N, 3).T.astype(float)
    length = np.sqrt(A * A + B * B)
    d = np.abs(C) / length
    sign = np.where(C > 0, -1.0, 1.0)
    theta = np.arctan2(B * sign, A * sign)  # 直線の方を向く角度

    def count(r):  # 距離 r 以下の交点の数
        use = d < r
        if use.sum() < 2:
            return 0
        half = np.arccos(d[use] / r)
        t = theta[use]
        p = (t - half) % (2 * np.pi)
        q = (t + half) % (2 * np.pi)
        a, b = np.minimum(p, q), np.maximum(p, q)
        order = np.argsort(a)
        a, b = a[order], b[order]
        n = len(a)
        overlap = int((np.searchsorted(a, b) - np.arange(1, n + 1)).sum())
        rank = np.empty(n, dtype=np.int64)
        rank[np.argsort(b)] = np.arange(n)
        return overlap - inversions(rank)

    low, high = 0.0, 4e6
    for _ in range(50):
        middle = (low + high) / 2
        if count(middle) >= K:
            high = middle
        else:
            low = middle
    print(high)


main()
