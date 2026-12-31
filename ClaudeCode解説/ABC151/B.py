N, K, M = map(int, input().split())
need = max(0, N * M - sum(map(int, input().split())))
print(need if need <= K else -1)
