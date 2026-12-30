import sys
sys.setrecursionlimit(10**5)


class MaxFlow:  # Dinic 法
    def __init__(self, n):
        self.n = n
        self.graph = [[] for _ in range(n)]

    def add(self, u, v, cap):
        self.graph[u].append([v, cap, len(self.graph[v])])
        self.graph[v].append([u, 0, len(self.graph[u]) - 1])

    def dfs(self, v, t, f):
        if v == t:
            return f
        sent = 0
        while self.it[v] < len(self.graph[v]):
            edge = self.graph[v][self.it[v]]
            to, cap, rev = edge
            if cap > 0 and self.level[to] == self.level[v] + 1:
                d = self.dfs(to, t, min(f - sent, cap))
                if d > 0:
                    edge[1] -= d
                    self.graph[to][rev][1] += d
                    sent += d
                    if sent == f:
                        return sent
            self.it[v] += 1
        return sent

    def run(self, s, t):
        total = 0
        while True:
            self.level = [-1] * self.n
            self.level[s] = 0
            queue = [s]
            for v in queue:
                for to, cap, _ in self.graph[v]:
                    if cap > 0 and self.level[to] < 0:
                        self.level[to] = self.level[v] + 1
                        queue.append(to)
            if self.level[t] < 0:
                return total
            self.it = [0] * self.n
            total += self.dfs(s, t, 10**18)


H, W = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(H)]
R = [sum(row) for row in A]
C = [sum(col) for col in zip(*A)]
flow = MaxFlow(H + W + 2)
s, t = H + W, H + W + 1
total = 0
for i in range(H):
    if R[i] > 0:
        total += R[i]
        flow.add(s, i, R[i])
for j in range(W):
    if C[j] > 0:
        total += C[j]
        flow.add(H + j, t, C[j])
for i in range(H):
    for j in range(W):
        if R[i] > 0 and C[j] > 0 and A[i][j] != 0:
            flow.add(i, H + j, A[i][j] if A[i][j] > 0 else 10**15)
print(total - flow.run(s, t))
