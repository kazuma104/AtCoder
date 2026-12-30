import sys
sys.setrecursionlimit(10**5)


class MaxFlow:  # Dinic 法
    def __init__(self, n):
        self.n = n
        self.graph = [[] for _ in range(n)]

    def add(self, u, v, cap):
        edge = [v, cap, len(self.graph[v])]
        self.graph[u].append(edge)
        self.graph[v].append([u, 0, len(self.graph[u]) - 1])
        return edge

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


primes = [p for p in range(2, 4500) if all(p % q for q in range(2, int(p**0.5) + 1))]


def is_prime(x):
    for p in primes:
        if p * p > x:
            return True
        if x % p == 0:
            return False
    return True


N = int(input())
numbers = [tuple(map(int, input().split())) for _ in range(N)]
flow = MaxFlow(N + 2)
s, t = N, N + 1
one_edge = None
one_count = 0
for i, (a, b) in enumerate(numbers):
    if a % 2 == 0:
        flow.add(i, t, b)
    elif a == 1:
        one_edge = flow.add(s, i, 0)  # 最初は使わない
        one_count = b
    else:
        flow.add(s, i, b)
for i, (a, _) in enumerate(numbers):
    for j, (c, _) in enumerate(numbers):
        if a % 2 == 1 and c % 2 == 0 and is_prime(a + c):
            flow.add(i, j, 10**12)
ans = flow.run(s, t)
if one_edge:
    one_edge[1] = one_count
    used = flow.run(s, t)  # 偶数との組に必要な 1 の個数
    ans += used + (one_count - used) // 2
print(ans)
