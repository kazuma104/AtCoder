from collections import deque

R, C = map(int, input().split())
sy, sx = map(int, input().split())
gy, gx = map(int, input().split())
grid = [input() for _ in range(R)]

sy, sx, gy, gx = sy - 1, sx - 1, gy - 1, gx - 1  # 0 始まりに直す

dist = [[-1] * C for _ in range(R)]
dist[sy][sx] = 0
queue = deque([(sy, sx)])

while queue:
    y, x = queue.popleft()
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        ny, nx = y + dy, x + dx
        if grid[ny][nx] == "." and dist[ny][nx] == -1:
            dist[ny][nx] = dist[y][x] + 1
            queue.append((ny, nx))

print(dist[gy][gx])
