import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    trains = [[] for _ in range(N + 1)]  # 着く駅ごと
    for i in range(2, 2 + 6 * M, 6):
        l, d, k, c, a, b = data[i:i + 6]
        trains[b].append((l, d, k, c, a))
    f = [-1] * (N + 1)
    f[N] = 1 << 62
    heap = [(-f[N], N)]
    while heap:
        t, v = heappop(heap)
        t = -t
        if t < f[v]:
            continue
        for l, d, k, c, a in trains[v]:
            rest = t - c - l
            if rest >= 0:
                s = l + min(k - 1, rest // d) * d
                if s > f[a]:
                    f[a] = s
                    heappush(heap, (-s, a))
    for v in range(1, N):
        print(f[v] if f[v] >= 0 else "Unreachable")


main()
