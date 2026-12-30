N, M = map(int, input().split())
power = [1] * (N + 1)
for i in range(N):
    power[i + 1] = power[i] * N % M
ans = 0
ways = 1  # N (N-1) ... (N-k+1)
for k in range(1, N + 1):
    ways = ways * (N - k + 1) % M
    ans += ways * (k * (k - 1) // 2) % M * power[N - k]
print(ans % M)
