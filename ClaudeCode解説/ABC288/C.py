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
    a, b = map(int, input().split())
    a, b = find(a), find(b)
    if a == b:
        ans += 1
    else:
        parent[a] = b
print(ans)
