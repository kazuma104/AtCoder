N, K = map(int, input().split())
print(sum(sum(map(int, str(n))) == K for n in range(1, N + 1)))
