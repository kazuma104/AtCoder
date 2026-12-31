import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)
MOD = 998244353


def search(start, block=0):
    # block へは行かずに、start からの距離と親を調べる
    dist = [-1] * (N + 1)
    parent = [0] * (N + 1)
    dist[start] = 0
    order = [start]
    for v in order:
        for to in graph[v]:
            if dist[to] < 0 and to != block:
                dist[to] = dist[v] + 1
                parent[to] = v
                order.append(to)
    return dist, parent, order


p = search(1)[2][-1]
dist, parent, order = search(p)
q = order[-1]
D = dist[q]
center = q
for _ in range(D // 2):
    center = parent[center]

if D % 2 == 1:
    other = parent[center]
    a = search(center, other)[0].count(D // 2)
    b = search(other, center)[0].count(D // 2)
    print(a * b % MOD)
else:
    dist, parent, order = search(center)
    # 枝（center の子）ごとに、距離 D/2 の頂点を数える
    count = [1 if d == D // 2 else 0 for d in dist]
    for v in reversed(order):
        if dist[v] > 1:
            count[parent[v]] += count[v]
    ans = 1
    for to in graph[center]:
        ans = ans * (count[to] + 1) % MOD
    print((ans - 1 - dist.count(D // 2)) % MOD)
