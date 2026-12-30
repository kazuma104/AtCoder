import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W = data[0], data[1]
    A = data[2:]
    n = H * W
    # 0 〜 n-1 はマス、n + u は白のマス u の専用の「空き」
    match = [-1] * (2 * n)  # 黒（または空き） -> 白
    p = [0] * n  # 白のポテンシャル
    q = [0] * (2 * n)  # 黒のポテンシャル
    for start in range(n):
        if (start // W + start % W) % 2:
            continue
        came = {}  # 黒 -> どの白から来たか
        dist = {}
        done = []
        heap = []
        u, d = start, 0
        while True:
            i, j = divmod(u, W)
            near = [(n + u, 0)]
            if i > 0:
                near.append((u - W, A[u] + A[u - W]))
            if i < H - 1:
                near.append((u + W, A[u] + A[u + W]))
            if j > 0:
                near.append((u - 1, A[u] + A[u - 1]))
            if j < W - 1:
                near.append((u + 1, A[u] + A[u + 1]))
            if u == start:
                p[u] = min(c - q[v] for v, c in near)
            for v, c in near:
                e = d + c - p[u] - q[v]
                if v not in dist or e < dist[v]:
                    dist[v] = e
                    came[v] = u
                    heappush(heap, (e, v))
            while True:
                d, v = heappop(heap)
                if d == dist[v]:
                    break
            if match[v] < 0:
                break
            done.append((d, v))
            dist[v] = -1  # もう決まった
            u = match[v]
        # ポテンシャルを直す
        p[start] += d
        for e, x in done:
            q[x] -= d - e
            p[match[x]] += d - e
        # 組を順にずらす
        while True:
            u = came[v]
            before = -1
            for _, x in done:
                if match[x] == u:
                    before = x
                    break
            match[v] = u
            if u == start:
                break
            v = before
    ans = sum(A)
    for v in range(n):
        if match[v] >= 0:
            ans -= A[v] + A[match[v]]
    print(ans)


main()
