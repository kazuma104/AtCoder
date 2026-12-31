N, M = map(int, input().split())
S = list(map(int, input()))
T = list(map(int, input()))
print(min(sum((S[i + j] - T[j]) % 10 for j in range(M)) for i in range(N - M + 1)))
