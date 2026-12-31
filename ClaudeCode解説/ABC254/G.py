import sys
from bisect import bisect_right


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, Q = data[:3]
    pos = 3
    building = [[] for _ in range(N + 1)]
    for _ in range(M):
        a, b, c = data[pos:pos + 3]
        pos += 3
        building[a].append((b, c))
    lows = [[] for _ in range(N + 1)]  # まとめた後の下の端と上の端
    highs = [[] for _ in range(N + 1)]
    elevators = []
    for v in range(1, N + 1):
        building[v].sort()
        for b, c in building[v]:
            if highs[v] and b <= highs[v][-1]:
                highs[v][-1] = max(highs[v][-1], c)
            else:
                lows[v].append(b)
                highs[v].append(c)
        elevators += zip(lows[v], highs[v])

    elevators.sort()
    bottoms = [b for b, c in elevators]
    E = len(elevators)
    # best[i] = 最初の i+1 個の中で、一番上まで行ける階
    best = []
    for b, c in elevators:
        best.append(max(c, best[-1]) if best else c)
    # up[0][i] = 階 best[i] から 1 回乗りかえた後の番号（best の番号で表す）
    up = [[bisect_right(bottoms, h) - 1 for h in best]]
    while (1 << len(up)) <= E:
        last = up[-1]
        up.append([last[i] for i in last])

    out = []
    for _ in range(Q):
        x, y, z, w = data[pos:pos + 4]
        pos += 4
        if y > w:
            x, y, z, w = z, w, x, y
        i = bisect_right(lows[x], y) - 1
        h = max(y, highs[x][i]) if i >= 0 else y  # ここから上に行ける階
        if x == z and h >= w:
            out.append(w - y)
            continue
        i = bisect_right(lows[z], w) - 1
        g = lows[z][i] if i >= 0 and highs[z][i] >= w else w
        if h >= g:
            out.append(w - y + 1)
            continue
        i = bisect_right(bottoms, h) - 1  # 1 回乗りかえる
        if i < 0 or best[i] <= h:
            out.append(-1)
            continue
        times = 1
        if best[i] < g:
            for k in range(len(up) - 1, -1, -1):
                if best[up[k][i]] < g:  # まだ届かない間は進む
                    i = up[k][i]
                    times += 1 << k
            i = up[0][i]
            times += 1
        out.append(w - y + times + 1 if best[i] >= g else -1)
    print("\n".join(map(str, out)))


main()
