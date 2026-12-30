H, W, K = map(int, input().split())
MOD = 10**9 + 7

# 1段の横線の引き方（1が隣り合わないもの）
patterns = [bits for bits in range(1 << (W - 1)) if bits & (bits >> 1) == 0]

dp = [0] * W
dp[0] = 1
for _ in range(H):
    new = [0] * W
    for bits in patterns:
        for j in range(W):
            if bits >> j & 1:  # j と j+1 の間に横線
                new[j + 1] += dp[j]
            elif j > 0 and bits >> (j - 1) & 1:  # j-1 と j の間に横線
                new[j - 1] += dp[j]
            else:
                new[j] += dp[j]
    dp = [x % MOD for x in new]
print(dp[K - 1])
