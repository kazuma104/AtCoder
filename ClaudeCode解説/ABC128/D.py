N, K = map(int, input().split())
V = list(map(int, input().split()))

best = 0
limit = min(N, K)
for a in range(limit + 1):
    for b in range(limit - a + 1):
        have = sorted(V[:a] + V[N - b:])
        back = K - a - b  # 戻せる回数
        # 小さい方から back 個のうち、負のものは戻す
        value = sum(v for i, v in enumerate(have) if i >= back or v > 0)
        best = max(best, value)
print(best)
