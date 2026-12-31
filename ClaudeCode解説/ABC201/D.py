H, W = map(int, input().split())
A = [[1 if c == "+" else -1 for c in input()] for _ in range(H)]
MINUS = -10**9

dp = [0] * W  # 1つ下の行の結果
for i in range(H - 1, -1, -1):
    new = [0] * W
    for j in range(W - 1, -1, -1):
        best = MINUS
        if i < H - 1:
            best = A[i + 1][j] - dp[j]
        if j < W - 1:
            best = max(best, A[i][j + 1] - new[j + 1])
        new[j] = best if best > MINUS else 0
    dp = new

if dp[0] > 0:
    print("Takahashi")
elif dp[0] < 0:
    print("Aoki")
else:
    print("Draw")
