import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

MOD = 10**9 + 7
inv = [0, 1]  # inv[i] = i の逆元
for i in range(2, N + 1):
    inv.append(MOD - (MOD // i) * inv[MOD % i] % MOD)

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

ans = [1] * (N + 1)
for v in range(1, N + 1):  # N! ÷ (部分木の大きさの積)
    ans[1] = ans[1] * v % MOD * inv[size[v]] % MOD
for v in order[1:]:
    ans[v] = ans[parent[v]] * size[v] % MOD * inv[N - size[v]] % MOD
print("\n".join(map(str, ans[1:])))
