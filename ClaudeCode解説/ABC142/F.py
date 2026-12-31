import sys
from collections import deque
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    a, b = map(int, input().split())
    graph[a].append(b)


def shortest_cycle(s):
    # s を通る一番短い閉路の頂点を返す
    before = [0] * (N + 1)
    queue = deque([s])
    while queue:
        v = queue.popleft()
        for u in graph[v]:
            if u == s:  # 戻ってきた
                cycle = [v]
                while v != s:
                    v = before[v]
                    cycle.append(v)
                return cycle[::-1]
            if before[u] == 0:
                before[u] = v
                queue.append(u)
    return None


best = None
for s in range(1, N + 1):
    cycle = shortest_cycle(s)
    if cycle and (best is None or len(cycle) < len(best)):
        best = cycle

if best is None:
    print(-1)
else:
    print(len(best))
    for v in best:
        print(v)
