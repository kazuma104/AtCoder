def main():
    N, M = map(int, input().split())
    squares = {i * i: i for i in range(N)}
    moves = []
    for i in range(N):
        j = squares.get(M - i * i)
        if j is not None:
            moves += {(i, j), (-i, j), (i, -j), (-i, -j)}
    dist = [[-1] * N for _ in range(N)]
    dist[0][0] = 0
    queue = [(0, 0)]
    for i, j in queue:
        d = dist[i][j] + 1
        for di, dj in moves:
            x, y = i + di, j + dj
            if 0 <= x < N and 0 <= y < N and dist[x][y] < 0:
                dist[x][y] = d
                queue.append((x, y))
    for row in dist:
        print(*row)


main()
