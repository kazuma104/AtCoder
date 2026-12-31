import sys
input = sys.stdin.readline

N, M = map(int, input().split())
parent = list(range(N + 1))


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


rings = 0
groups = N
for _ in range(M):
    a, _, c, _ = input().split()
    a, c = find(int(a)), find(int(c))
    if a == c:
        rings += 1
    else:
        parent[a] = c
        groups -= 1
print(rings, groups - rings)
