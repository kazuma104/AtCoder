import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N)]
for _ in range(N - 1):
    a, b, c = map(int, input().split())
    graph[a - 1].append((b - 1, c))
    graph[b - 1].append((a - 1, c))
D = list(map(int, input().split()))


def distances(start):
    dist = [-1] * N
    dist[start] = 0
    stack = [start]
    while stack:
        v = stack.pop()
        for to, c in graph[v]:
            if dist[to] < 0:
                dist[to] = dist[v] + c
                stack.append(to)
    return dist


def farthest(start):
    dist = distances(start)
    return max((i for i in range(N) if i != start), key=lambda i: dist[i] + D[i])


p = farthest(0)
q = farthest(p)
from_p = distances(p)
from_q = distances(q)
for i in range(N):
    best = 0
    if i != p:
        best = from_p[i] + D[p]
    if i != q:
        best = max(best, from_q[i] + D[q])
    print(best)
