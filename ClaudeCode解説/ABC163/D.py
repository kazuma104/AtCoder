N, K = map(int, input().split())
print(sum(k * (N - k + 1) + 1 for k in range(K, N + 2)) % (10**9 + 7))
