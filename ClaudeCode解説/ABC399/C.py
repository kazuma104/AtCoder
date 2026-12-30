import sys
input = sys.stdin.readline

N, M = map(int, input().split())
parent = list(range(N + 1))


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


ans = 0
for _ in range(M):
    u, v = map(int, input().split())
    u, v = find(u), find(v)
    if u == v:
        ans += 1
    else:
        parent[u] = v
print(ans)
