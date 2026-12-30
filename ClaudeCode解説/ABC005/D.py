N = int(input())
D = [list(map(int, input().split())) for _ in range(N)]

# S[i][j] = 上から i 行、左から j 列の合計
S = [[0] * (N + 1) for _ in range(N + 1)]
for i in range(N):
    for j in range(N):
        S[i + 1][j + 1] = D[i][j] + S[i][j + 1] + S[i + 1][j] - S[i][j]

best = [0] * (N * N + 1)  # best[a] = a 個を焼くときの最大
for top in range(N):
    for bottom in range(top + 1, N + 1):
        for left in range(N):
            for right in range(left + 1, N + 1):
                area = (bottom - top) * (right - left)
                total = (S[bottom][right] - S[top][right]
                         - S[bottom][left] + S[top][left])
                if total > best[area]:
                    best[area] = total

# 「a 個まで」の最大に直す
for a in range(1, N * N + 1):
    best[a] = max(best[a], best[a - 1])

Q = int(input())
for _ in range(Q):
    print(best[int(input())])
