import sys
input = sys.stdin.readline

N, K = map(int, input().split())
functions = [tuple(map(int, input().split())) for _ in range(N)]
functions.sort(key=lambda f: -f[1] / (f[0] - 1) if f[0] > 1 else -1000)
NONE = -1
dp = [1] + [NONE] * K
for a, b in functions:
    for k in range(K, 0, -1):
        if dp[k - 1] != NONE:
            x = dp[k - 1] * a + b
            if x > dp[k]:
                dp[k] = x
print(dp[K])
