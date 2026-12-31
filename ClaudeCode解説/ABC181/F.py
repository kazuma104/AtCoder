from math import hypot

N = int(input())
P = [tuple(map(int, input().split())) for _ in range(N)]
TOP, BOTTOM = N, N + 1

edges = [(200, TOP, BOTTOM)]
for i, (x, y) in enumerate(P):
    edges.append((100 - y, i, TOP))
    edges.append((y + 100, i, BOTTOM))
    for j in range(i):
        edges.append((hypot(x - P[j][0], y - P[j][1]), i, j))
edges.sort()

parent = list(range(N + 2))


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


for length, a, b in edges:
    parent[find(a)] = find(b)
    if find(TOP) == find(BOTTOM):
        print(length / 2)
        break
