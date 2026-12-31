import sys
input = sys.stdin.readline

N, M = map(int, input().split())
p = [int(x) - 1 for x in input().split()]
parent = list(range(N))


def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


for _ in range(M):
    x, y = map(int, input().split())
    a, b = find(x - 1), find(y - 1)
    if a != b:
        parent[a] = b

print(sum(1 for i in range(N) if find(i) == find(p[i])))
