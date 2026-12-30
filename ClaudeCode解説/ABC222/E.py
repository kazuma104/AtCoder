import numpy as np

N, M, K = map(int, input().split())
A = list(map(int, input().split()))
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

parent = [0] * (N + 1)
depth = [0] * (N + 1)
order = [1]
for v in order:
    for to in graph[v]:
        if to != parent[v]:
            parent[to] = v
            depth[to] = depth[v] + 1
            order.append(to)

count = [0] * (N + 1)  # 頂点 v と親の間の辺を通る回数
for a, b in zip(A, A[1:]):
    while a != b:  # 深い方を上へ
        if depth[a] < depth[b]:
            a, b = b, a
        count[a] += 1
        a = parent[a]

S = sum(count)
if (S + K) % 2 == 1 or not 0 <= S + K <= 2 * S:
    print(0)
else:
    R = (S + K) // 2
    dp = np.zeros(R + 1, dtype=np.int64)
    dp[0] = 1
    for v in range(2, N + 1):
        c = count[v]
        if c <= R:
            new = dp.copy()
            new[c:] += dp[:R + 1 - c]
            dp = new % 998244353
    print(int(dp[R]))
