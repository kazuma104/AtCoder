import sys
import numpy as np

data = sys.stdin.buffer.read().split()
H, W = int(data[0]), int(data[1])
R = np.array(data[2:2 + H], dtype=np.int64)
C = np.array(data[2 + H:2 + H + W], dtype=np.int64)
A = np.frombuffer(b"".join(data[2 + H + W:]), dtype=np.uint8).astype(np.int64) - 48
INF = 10**18

# dp[t][r][i+1] = 今の斜めの線の、行 i のマスの最小の費用（前後に余分を付ける）
dp = np.full((2, 2, H + 2), INF, dtype=np.int64)
for t in range(2):
    for r in range(2):
        c = int(A[0]) ^ r ^ t
        dp[t, r, 1] = r * R[0] + c * C[0]
old = A[:1]  # 1 つ前の線の色（行 low_old から）
low_old = 0
for s in range(1, H + W - 1):
    low, high = max(0, s - W + 1), min(H - 1, s)  # この線の行の範囲
    rows = np.arange(low, high + 1)
    color = A[rows * W + s - rows]
    # 上のマス (i-1, j) の色
    up = np.zeros(high - low + 1, dtype=np.int64)
    up_rows = rows - 1
    inside = (up_rows >= low_old) & (up_rows < low_old + len(old))
    up[inside] = old[up_rows[inside] - low_old]
    new = np.full_like(dp, INF)
    for t in range(2):
        for r in range(2):
            c = color ^ r ^ t
            from_left = dp[t, r, low + 1:high + 2] + c * C[s - rows]
            before = up ^ c ^ t  # 上のマスの行を反転したか
            above = np.where(before == 0, dp[t, 0, low:high + 1], dp[t, 1, low:high + 1])
            new[t, r, low + 1:high + 2] = np.minimum(from_left, above + r * R[rows])
    dp = np.minimum(new, INF)
    old = color
    low_old = low
print(int(dp[:, :, H].min()))
