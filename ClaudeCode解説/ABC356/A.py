N, L, R = map(int, input().split())
print(*range(1, L), *range(R, L - 1, -1), *range(R + 1, N + 1))
