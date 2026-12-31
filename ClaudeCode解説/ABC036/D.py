import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

# 根(1)から順に並べる
parent = [0] * (N + 1)
order = [1]
for v in order:
    for u in graph[v]:
        if u != parent[v]:
            parent[u] = v
            order.append(u)

MOD = 10**9 + 7
white = [1] * (N + 1)
black = [1] * (N + 1)
for v in reversed(order):  # 子から先に計算する
    p = parent[v]
    white[p] = white[p] * (white[v] + black[v]) % MOD
    black[p] = black[p] * white[v] % MOD

print((white[1] + black[1]) % MOD)
