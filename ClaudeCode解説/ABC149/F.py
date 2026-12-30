import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

parent = [0] * (N + 1)
order = [1]
for v in order:  # 根から順に並べる
    for u in graph[v]:
        if u != parent[v]:
            parent[u] = v
            order.append(u)

size = [1] * (N + 1)
for v in reversed(order):
    size[parent[v]] += size[v]

MOD = 10**9 + 7
HALF = (MOD + 1) // 2  # 1/2
power = [1] * (N + 1)  # (1/2) の累乗
for i in range(N):
    power[i + 1] = power[i] * HALF % MOD

ans = 1 - power[N]  # S が空でない確率
for v in range(2, N + 1):
    s = size[v]
    ans += (1 - power[s]) * (1 - power[N - s])
ans -= N * HALF
print(ans % MOD)
