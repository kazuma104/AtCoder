import sys
input = sys.stdin.readline

N = int(input())
edges = []
for _ in range(N - 1):
    u, v, w = map(int, input().split())
    edges.append((w, u, v))
edges.sort()

parent = list(range(N + 1))
size = [1] * (N + 1)


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


ans = 0
for w, u, v in edges:
    u, v = find(u), find(v)
    ans += size[u] * size[v] * w
    if size[u] < size[v]:
        u, v = v, u
    parent[v] = u
    size[u] += size[v]
print(ans)
