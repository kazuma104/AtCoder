import sys
from collections import deque
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

sign = [0] * (N + 1)  # 道しるべ
sign[1] = 1
queue = deque([1])
while queue:
    v = queue.popleft()
    for u in graph[v]:
        if sign[u] == 0:
            sign[u] = v
            queue.append(u)
print("Yes")
print("\n".join(map(str, sign[2:])))
