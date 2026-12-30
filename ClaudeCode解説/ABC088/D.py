from collections import deque

H, W = map(int, input().split())
s = [input() for _ in range(H)]

dist = [[-1] * W for _ in range(H)]
dist[0][0] = 0
queue = deque([(0, 0)])
while queue:
    i, j = queue.popleft()
    for y, x in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
        if 0 <= y < H and 0 <= x < W and s[y][x] == "." and dist[y][x] == -1:
            dist[y][x] = dist[i][j] + 1
            queue.append((y, x))

goal = dist[H - 1][W - 1]
if goal == -1:
    print(-1)
else:
    white = sum(row.count(".") for row in s)
    print(white - (goal + 1))
