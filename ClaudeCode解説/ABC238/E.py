import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
parent = list(range(N + 1))


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


for _ in range(Q):
    l, r = map(int, input().split())
    parent[find(l - 1)] = find(r)
print("Yes" if find(0) == find(N) else "No")
