import sys
input = sys.stdin.readline

N, M = map(int, input().split())
parent = list(range(N + 1))


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


degree = [0] * (N + 1)
ok = True
for _ in range(M):
    a, b = map(int, input().split())
    degree[a] += 1
    degree[b] += 1
    a, b = find(a), find(b)
    if a == b:  # 輪ができる
        ok = False
    parent[a] = b
print("Yes" if ok and max(degree) <= 2 else "No")
