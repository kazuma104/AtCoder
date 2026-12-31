N, K = map(int, input().split())
p = list(map(int, input().split()))
now = best = sum(p[:K])
for i in range(K, N):
    now += p[i] - p[i - K]
    best = max(best, now)
print((best + K) / 2)
