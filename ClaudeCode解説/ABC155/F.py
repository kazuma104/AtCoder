import sys
from bisect import bisect_left, bisect_right
input = sys.stdin.readline

N, M = map(int, input().split())
bombs = sorted(tuple(map(int, input().split())) for _ in range(N))
A = [a for a, b in bombs]
B = [0] + [b for a, b in bombs] + [0]
diff = [B[i] ^ B[i + 1] for i in range(N + 1)]  # 境目 0〜N

graph = [[] for _ in range(N + 1)]
for j in range(1, M + 1):
    L, R = map(int, input().split())
    l = bisect_left(A, L)
    r = bisect_right(A, R)
    if l != r:  # 範囲に爆弾がある
        graph[l].append((r, j))
        graph[r].append((l, j))

seen = [False] * (N + 1)
answer = []
possible = True
for root in range(N + 1):
    if seen[root]:
        continue
    seen[root] = True
    order = [(root, 0, 0)]  # (頂点, 親, 親への辺)
    for v, parent, edge in order:
        for u, j in graph[v]:
            if not seen[u]:
                seen[u] = True
                order.append((u, v, j))
    for v, parent, edge in reversed(order[1:]):  # 葉から順に
        if diff[v] == 1:
            answer.append(edge)
            diff[parent] ^= 1
    if diff[root] == 1:
        possible = False

if possible:
    print(len(answer))
    print(*sorted(answer))
else:
    print(-1)
