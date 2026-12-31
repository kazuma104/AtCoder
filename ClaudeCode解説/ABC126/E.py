import sys
input = sys.stdin.readline

N, M = map(int, input().split())
parent = list(range(N + 1))


def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


groups = N
for _ in range(M):
    x, y, z = map(int, input().split())
    x, y = find(x), find(y)
    if x != y:
        parent[x] = y
        groups -= 1
print(groups)
