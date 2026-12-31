import sys
input = sys.stdin.readline

H, W, K = map(int, input().split())
x1, y1, x2, y2 = map(int, input().split())
WIDTH = W + 2
INF = 10**9

# 蓮の葉と外側は -1（いつも「d 以下」なので止まる）
dist = [-1] * WIDTH
for _ in range(H):
    dist.append(-1)
    dist += [INF if c == "." else -1 for c in input().strip()]
    dist.append(-1)
dist += [-1] * WIDTH

start = x1 * WIDTH + y1
goal = x2 * WIDTH + y2
dist[start] = 0
now = [start]
d = 0
while now and dist[goal] == INF:
    d += 1
    following = []
    for v in now:
        for step in (1, -1, WIDTH, -WIDTH):
            u = v
            for _ in range(K):
                u += step
                if dist[u] < d:
                    break
                if dist[u] == INF:
                    dist[u] = d
                    following.append(u)
    now = following
print(dist[goal] if dist[goal] != INF else -1)
