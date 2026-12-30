import numpy as np

N, P = map(int, input().split())
# total[j][i+1] = dp[j][0] + ... + dp[j][i]
total = np.zeros((N + 1, N + 2), dtype=np.int64)
total[0, 1:] = 1  # 空の文字列
ans = 0
for j in range(2, N):
    dp = np.zeros(N + 1, dtype=np.int64)
    for d in range(1, 5):  # 個数の桁数
        k = j - 1 - d
        if k < 0:
            break
        low, high = 10**(d - 1), 10**d - 1
        # i - l が i-high 〜 i-low の範囲の合計
        if low <= N:
            dp[low:] += total[k, 1:N + 2 - low]
        if high + 1 <= N:
            dp[high + 1:] -= total[k, 1:N + 1 - high]
    dp = dp % P * 25 % P
    total[j, 1:] = np.cumsum(dp) % P
    ans += int(dp[N])
print(ans * 26 * pow(25, P - 2, P) % P)
