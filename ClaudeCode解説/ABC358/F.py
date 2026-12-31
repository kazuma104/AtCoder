N, M, K = map(int, input().split())
if K < N or (K - N) % 2 == 1:
    print("No")
else:
    extra = (K - N) // 2  # あと何回のばすか
    path = []
    for i in range(0, N - 1, 2):  # i 行目と i+1 行目の組
        c = min(extra, M - 1)  # 左に進む列の数
        extra -= c
        path += [(i, j) for j in range(M - 1, M - 2 - c, -1)]
        if i == N - 3 and extra > 0:  # N が奇数で、まだ足りない（c = M - 1）
            j = 0
            while j < M:
                if extra > 0 and j + 1 < M - 1:  # 最後の行に下りてもどる
                    path += [(i + 1, j), (i + 2, j), (i + 2, j + 1), (i + 1, j + 1)]
                    extra -= 1
                    j += 2
                else:
                    path.append((i + 1, j))
                    j += 1
        else:
            path += [(i + 1, j) for j in range(M - 1 - c, M)]
    if N % 2 == 1:
        path.append((N - 1, M - 1))
    # 迷路を文字で作る
    maze = [["+"] * (2 * M + 1) for _ in range(2 * N + 1)]
    for i in range(N):
        for j in range(M):
            maze[2 * i + 1][2 * j + 1] = "o"
            if j + 1 < M:
                maze[2 * i + 1][2 * j + 2] = "|"
            if i + 1 < N:
                maze[2 * i + 2][2 * j + 1] = "-"
    maze[0][2 * M - 1] = "S"
    maze[2 * N][2 * M - 1] = "G"
    for (a, b), (c, d) in zip(path, path[1:]):
        maze[a + c + 1][b + d + 1] = "."
    print("Yes")
    for row in maze:
        print("".join(row))
