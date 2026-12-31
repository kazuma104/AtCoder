import sys
from heapq import heapify, heappush, heappop
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
count = [0] * (N + 1)  # 入ってくる矢印の数
for _ in range(M):
    a, b = map(int, input().split())
    graph[a].append(b)
    count[b] += 1

heap = [v for v in range(1, N + 1) if count[v] == 0]
heapify(heap)
answer = []
while heap:
    v = heappop(heap)
    answer.append(v)
    for to in graph[v]:
        count[to] -= 1
        if count[to] == 0:
            heappush(heap, to)
print(*answer if len(answer) == N else [-1])
