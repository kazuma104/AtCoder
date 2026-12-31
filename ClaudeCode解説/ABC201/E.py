import sys
import numpy as np
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v, w = map(int, input().split())
    graph[u].append((v, w))
    graph[v].append((u, w))

d = [-1] * (N + 1)
d[1] = 0
stack = [1]
while stack:
    v = stack.pop()
    for to, w in graph[v]:
        if d[to] < 0:
            d[to] = d[v] ^ w
            stack.append(to)

D = np.array(d[1:], dtype=np.int64)
ans = 0
for k in range(60):
    ones = int(((D >> k) & 1).sum())
    ans += ones * (N - ones) << k
print(ans % (10**9 + 7))
