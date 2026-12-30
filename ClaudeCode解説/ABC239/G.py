import sys
from collections import deque


def main():
    data = list(map(int, sys.stdin.read().split()))
    N, M = data[0], data[1]
    c = data[2 + 2 * M:]
    INF = 10**15
    V = 2 * N  # 入口 v、出口 v + N
    cap = [dict() for _ in range(V)]  # cap[a][b] = あと流せる量
    for v in range(N):
        cap[v][v + N] = c[v] if 0 < v < N - 1 else INF
        cap[v + N][v] = 0
    for i in range(M):
        a, b = data[2 + 2 * i] - 1, data[3 + 2 * i] - 1
        for x, y in ((a, b), (b, a)):  # x の出口 → y の入口
            cap[x + N][y] = INF
            cap[y].setdefault(x + N, 0)

    S, T = 0, 2 * N - 1
    total = 0
    while True:
        before = [-1] * V
        before[S] = S
        queue = deque([S])
        while queue and before[T] < 0:
            v = queue.popleft()
            for to, x in cap[v].items():
                if x > 0 and before[to] < 0:
                    before[to] = v
                    queue.append(to)
        if before[T] < 0:
            break
        flow = INF
        v = T
        while v != S:
            flow = min(flow, cap[before[v]][v])
            v = before[v]
        v = T
        while v != S:
            cap[before[v]][v] -= flow
            cap[v][before[v]] += flow
            v = before[v]
        total += flow

    walls = [v + 1 for v in range(N) if before[v] >= 0 and before[v + N] < 0]
    print(total)
    print(len(walls))
    print(*walls)


main()
