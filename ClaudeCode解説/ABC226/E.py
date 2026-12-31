import sys
input = sys.stdin.readline

N, M = map(int, input().split())
parent = list(range(N + 1))


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


edges = []
for _ in range(M):
    u, v = map(int, input().split())
    edges.append(u)
    parent[find(u)] = find(v)

vertex_count = [0] * (N + 1)
edge_count = [0] * (N + 1)
for v in range(1, N + 1):
    vertex_count[find(v)] += 1
for u in edges:
    edge_count[find(u)] += 1
if vertex_count == edge_count:
    groups = sum(1 for c in vertex_count if c > 0)
    print(pow(2, groups, 998244353))
else:
    print(0)
