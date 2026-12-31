import numpy as np

N, K, P = map(int, input().split())
dp = np.zeros((1, 1, K + 1), dtype=np.int64)
dp[0, 0, 0] = 1
for i in range(1, N):
    # s[x][y] = 順位が x 未満、y 未満の合計
    s = np.zeros((i + 1, i + 1, K + 1), dtype=np.int64)
    s[1:, 1:] = np.cumsum(np.cumsum(dp, axis=0) % P, axis=1) % P
    all_a = s[-1:, :, :]  # A は全部、B は y 未満
    all_b = s[:, -1:, :]  # A は x 未満、B は全部
    total = s[-1:, -1:, :]
    both_down = total - all_a - all_b + s
    same = (s + both_down) % P
    different = (all_a + all_b - 2 * s) % P
    dp = different
    dp[:, :, 1:] = (dp[:, :, 1:] + same[:, :, :-1]) % P
print(int(dp[:, :, K].sum() % P))
