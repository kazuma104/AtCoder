N, K = map(int, input().split())

if K == 0:
    print(N * N)
else:
    ans = 0
    for b in range(K + 1, N + 1):
        rounds, rest = divmod(N + 1, b)  # 0 ~ N の N+1 個
        ans += rounds * (b - K) + max(0, rest - K)
    print(ans)
