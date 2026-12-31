N, M = map(int, input().split())
S = [input() for _ in range(N)]
T = [input() for _ in range(M)]
for a in range(N - M + 1):
    for b in range(N - M + 1):
        if [r[b:b + M] for r in S[a:a + M]] == T:
            print(a + 1, b + 1)
