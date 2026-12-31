import sys
from heapq import heappush, heappop
sys.setrecursionlimit(10**5)


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    A = [0] + data[2:2 + N]
    # 頂点 1 〜 N-1: 差の場所、N: 外（いくらでも出せる）、0: 出発点、N + 1: 終点
    INF = 1 << 60
    graph = [[] for _ in range(N + 2)]  # [行き先, 残りの量, 費用, 逆向きの辺の番号]

    def add(u, v, capacity, cost):
        graph[u].append([v, capacity, cost, len(graph[v])])
        graph[v].append([u, 0, -cost, len(graph[u]) - 1])

    need = 0
    for i in range(1, N):
        d = A[i + 1] - A[i]
        if d > 0:
            add(0, i, d, 0)
        elif d < 0:
            add(i, N + 1, -d, 0)
            need -= d
    add(0, N, INF, 0)
    for l, r in set(zip(data[2 + N::2], data[3 + N::2])):
        if l > 1:
            add(r, l - 1, INF, 1)
    goal = N + 1
    potential = [0] * (N + 2)
    flow = cost = 0
    while flow < need:
        # ダイクストラ法
        dist = [INF] * (N + 2)
        dist[0] = 0
        heap = [(0, 0)]
        while heap:
            d, v = heappop(heap)
            if d > dist[v]:
                continue
            for u, c, w, _ in graph[v]:
                e = d + w + potential[v] - potential[u]
                if c > 0 and e < dist[u]:
                    dist[u] = e
                    heappush(heap, (e, u))
        if dist[goal] >= INF:
            print(-1)
            return
        for v in range(N + 2):
            potential[v] += min(dist[v], dist[goal])
        # 費用が一番安い道だけを使って、流せるだけ流す
        while True:
            level = [-1] * (N + 2)
            level[0] = 0
            queue = [0]
            for v in queue:
                for u, c, w, _ in graph[v]:
                    if c > 0 and level[u] < 0 and w + potential[v] == potential[u]:
                        level[u] = level[v] + 1
                        queue.append(u)
            if level[goal] < 0:
                break
            place = [0] * (N + 2)

            def push(v, f):
                if v == goal:
                    return f
                while place[v] < len(graph[v]):
                    e = graph[v][place[v]]
                    u, c, w, back = e
                    if c > 0 and level[u] == level[v] + 1 and w + potential[v] == potential[u]:
                        x = push(u, min(f, c))
                        if x:
                            e[1] -= x
                            graph[u][back][1] += x
                            return x
                    place[v] += 1
                return 0

            while True:
                f = push(0, INF)
                if f == 0:
                    break
                flow += f
                cost += f * potential[goal]
    print(cost)


main()
