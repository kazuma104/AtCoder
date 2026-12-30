import sys
input = sys.stdin.readline

N, M = map(int, input().split())
edges = set()
for _ in range(M):
    u, v = map(int, input().split())
    if u != v:
        edges.add((min(u, v), max(u, v)))
print(M - len(edges))
