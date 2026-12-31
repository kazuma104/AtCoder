import sys

input = sys.stdin.readline
N, M = map(int, input().split())
g = [[] for _ in range(N + 1)]
for _ in range(M):
    a, b = map(int, input().split())
    g[a].append(b)
    g[b].append(a)
for i in range(1, N + 1):
    print(len(g[i]), *sorted(g[i]))
