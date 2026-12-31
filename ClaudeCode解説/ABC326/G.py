import sys


class MaxFlow:
    def __init__(self, n):
        self.graph = [[] for _ in range(n)]

    def add_edge(self, u, v, c):
        self.graph[u].append([v, c, len(self.graph[v])])
        self.graph[v].append([u, 0, len(self.graph[u]) - 1])

    def flow(self, s, t):
        total = 0
        while True:
            level = [-1] * len(self.graph)
            level[s] = 0
            queue = [s]
            for v in queue:
                for u, c, _ in self.graph[v]:
                    if c > 0 and level[u] < 0:
                        level[u] = level[v] + 1
                        queue.append(u)
            if level[t] < 0:
                return total
            index = [0] * len(self.graph)

            def push(v, limit):
                if v == t:
                    return limit
                sent = 0
                while index[v] < len(self.graph[v]):
                    e = self.graph[v][index[v]]
                    u, c, back = e
                    if c > 0 and level[u] == level[v] + 1:
                        f = push(u, min(c, limit - sent))
                        e[1] -= f
                        self.graph[u][back][1] += f
                        sent += f
                        if sent == limit:
                            return sent
                    index[v] += 1
                return sent

            total += push(s, 10**18)


def main():
    data = list(map(int, sys.stdin.read().split()))
    N, M = data[0], data[1]
    C = data[2:2 + N]
    A = data[2 + N:2 + N + M]
    L = data[2 + N + M:]
    s, t = 0, 1
    INF = 10**15
    network = MaxFlow(2 + M + 4 * N)

    def skill(j, k):  # スキル j をレベル k 以上にする（k = 2〜5）
        return 2 + M + 4 * j + k - 2

    for j in range(N):
        for k in range(2, 6):
            network.add_edge(skill(j, k), t, C[j])
            if k > 2:
                network.add_edge(skill(j, k), skill(j, k - 1), INF)
    for i in range(M):
        network.add_edge(s, 2 + i, A[i])
        for j in range(N):
            if L[i * N + j] > 1:
                network.add_edge(2 + i, skill(j, L[i * N + j]), INF)
    print(sum(A) - network.flow(s, t))


main()
