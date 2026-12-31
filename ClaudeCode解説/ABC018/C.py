from collections import deque

R, C, K = map(int, input().split())
grid = [input() for _ in range(R)]

INF = 10**9
dist = [[INF] * C for _ in range(R)]  # 一番近い黒までの距離
queue = deque()
for i in range(R):
    for j in range(C):
        if grid[i][j] == "x":
            dist[i][j] = 0
            queue.append((i, j))

while queue:
    i, j = queue.popleft()
    for ni, nj in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
        if 0 <= ni < R and 0 <= nj < C and dist[ni][nj] == INF:
            dist[ni][nj] = dist[i][j] + 1
            queue.append((ni, nj))

count = 0
for i in range(K - 1, R - K + 1):
    for j in range(K - 1, C - K + 1):
        if dist[i][j] >= K:
            count += 1
print(count)
