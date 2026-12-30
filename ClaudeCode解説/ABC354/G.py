import sys


def main():
    N = int(input())
    S = [input().strip() for _ in range(N)]
    A = list(map(int, input().split()))
    INF = 10**18
    s, t = 2 * N, 2 * N + 1
    graph = [[] for _ in range(t + 1)]
    to = []
    cap = []

    def add(u, v, c):
        graph[u].append(len(to))
        to.append(v)
        cap.append(c)
        graph[v].append(len(to))
        to.append(u)
        cap.append(0)

    for i in range(N):
        add(s, i, A[i])
        add(N + i, t, A[i])
        for j in range(N):
            if i != j and S[i] in S[j] and (S[i] != S[j] or i < j):
                add(i, N + j, INF)
    sys.setrecursionlimit(10000)

    def send(v, f):  # v から終点へ、f まで流す
        if v == t:
            return f
        used = 0
        while index[v] < len(graph[v]):
            e = graph[v][index[v]]
            u = to[e]
            if cap[e] and level[u] == level[v] + 1:
                x = send(u, min(f - used, cap[e]))
                cap[e] -= x
                cap[e ^ 1] += x
                used += x
                if used == f:
                    return used
            index[v] += 1
        return used

    flow = 0
    while True:
        level = [-1] * (t + 1)
        level[s] = 0
        queue = [s]
        for v in queue:
            for e in graph[v]:
                if cap[e] and level[to[e]] < 0:
                    level[to[e]] = level[v] + 1
                    queue.append(to[e])
        if level[t] < 0:
            break
        index = [0] * (t + 1)
        flow += send(s, INF)
    print(sum(A) - flow)


main()
