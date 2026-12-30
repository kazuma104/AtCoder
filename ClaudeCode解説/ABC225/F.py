from functools import cmp_to_key

N, K = map(int, input().split())
S = [input() for _ in range(N)]
S.sort(key=cmp_to_key(lambda a, b: -1 if a + b < b + a else 1))

BIG = "~"  # 英小文字より大きい文字
dp = [""] + [BIG] * K
for s in reversed(S):
    for k in range(K, 0, -1):
        if dp[k - 1] != BIG:
            dp[k] = min(dp[k], s + dp[k - 1])
print(dp[K])
