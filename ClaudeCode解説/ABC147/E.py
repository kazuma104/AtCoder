H, W = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(H)]
B = [list(map(int, input().split())) for _ in range(H)]

CENTER = 80 * (H + W)
dp = [[0] * W for _ in range(H)]
for i in range(H):
    for j in range(W):
        if i == 0 and j == 0:
            now = 1 << CENTER  # 差 0 だけ
        else:
            now = 0
            if i > 0:
                now |= dp[i - 1][j]
            if j > 0:
                now |= dp[i][j - 1]
        d = abs(A[i][j] - B[i][j])
        dp[i][j] = (now << d) | (now >> d)

last = dp[-1][-1]
v = 0
while not (last >> (CENTER + v) & 1 or last >> (CENTER - v) & 1):
    v += 1
print(v)
