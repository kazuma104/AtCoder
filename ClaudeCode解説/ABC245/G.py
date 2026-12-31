import sys
from heapq import heappush, heappop
input = sys.stdin.readline

N, M, K, L = map(int, input().split())
A = [0] + list(map(int, input().split()))
B = list(map(int, input().split()))
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v, c = map(int, input().split())
    graph[u].append((v, c))
    graph[v].append((u, c))

found = [[] for _ in range(N + 1)]  # (国, 距離) を 2 つまで
heap = [(0, b, A[b]) for b in B]
heap.sort()
while heap:
    d, v, country = heappop(heap)
    if len(found[v]) == 2 or (found[v] and found[v][0][0] == country):
        continue
    found[v].append((country, d))
    for to, c in graph[v]:
        if len(found[to]) < 2:
            heappush(heap, (d + c, to, country))

ans = []
for v in range(1, N + 1):
    ans.append(-1)
    for country, d in found[v]:
        if country != A[v]:
            ans[-1] = d
            break
print(*ans)
