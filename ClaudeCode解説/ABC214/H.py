import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, K = data[:3]
    graph = [[] for _ in range(N)]
    back = [[] for _ in range(N)]
    for i in range(M):
        a, b = data[3 + 2 * i] - 1, data[4 + 2 * i] - 1
        graph[a].append(b)
        back[b].append(a)
    X = data[3 + 2 * M:]

    # 頂点 1 から行ける頂点を、終わった順に並べる
    seen = [False] * N
    seen[0] = True
    finish = []
    used = [0] * N
    stack = [0]
    while stack:
        v = stack[-1]
        if used[v] < len(graph[v]):
            to = graph[v][used[v]]
            used[v] += 1
            if not seen[to]:
                seen[to] = True
                stack.append(to)
        else:
            finish.append(v)
            stack.pop()

    # 逆向きにたどって、強連結成分にまとめる（番号はトポロジカル順）
    group = [-1] * N
    weight = []
    for root in reversed(finish):
        if group[root] >= 0:
            continue
        g = len(weight)
        group[root] = g
        total = 0
        stack = [root]
        while stack:
            v = stack.pop()
            total += X[v]
            for to in back[v]:
                if seen[to] and group[to] < 0:
                    group[to] = g
                    stack.append(to)
        weight.append(total)
    G = len(weight)
    before = [0] * (G + 1)  # 前にある成分の合計
    for i in range(G):
        before[i + 1] = before[i] + weight[i]

    # 辺 e の逆向きは e ^ 1
    GOAL = 2 * G
    edges = [[] for _ in range(2 * G + 1)]
    to, cap, cost = [], [], []

    def add(a, b, c, d):
        edges[a].append(len(to))
        to.append(b)
        cap.append(c)
        cost.append(d)
        edges[b].append(len(to))
        to.append(a)
        cap.append(0)
        cost.append(-d)

    for g in range(G):  # 入口 2g、出口 2g+1
        add(2 * g, 2 * g + 1, 1, 0)
        add(2 * g, 2 * g + 1, K, weight[g])
        add(2 * g + 1, GOAL, K, before[G] - before[g + 1])
    for v in finish:
        g = group[v]
        for u in graph[v]:
            h = group[u]
            if g != h:
                add(2 * g + 1, 2 * h, K, before[h] - before[g + 1])

    INF = 10**18
    potential = [0] * (2 * G + 1)
    ans = 0
    for _ in range(K):
        dist = [INF] * (2 * G + 1)
        by = [-1] * (2 * G + 1)
        dist[0] = 0
        heap = [(0, 0)]
        while heap:
            d, v = heappop(heap)
            if d > dist[v]:
                continue
            if v == GOAL:
                break
            base = d + potential[v]
            for e in edges[v]:
                if cap[e]:
                    u = to[e]
                    new = base + cost[e] - potential[u]
                    if new < dist[u]:
                        dist[u] = new
                        by[u] = e
                        heappush(heap, (new, u))
        far = dist[GOAL]
        for v in range(2 * G + 1):
            potential[v] += min(dist[v], far)
        gain = before[G] - potential[GOAL]  # この人が拾う数
        if gain == 0:
            break
        ans += gain
        v = GOAL
        while v != 0:
            e = by[v]
            cap[e] -= 1
            cap[e ^ 1] += 1
            v = to[e ^ 1]
    print(ans)


main()
