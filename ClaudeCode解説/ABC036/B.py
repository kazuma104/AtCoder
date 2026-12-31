N = int(input())
S = [input() for _ in range(N)]
for j in range(N):
    print("".join(S[i][j] for i in range(N - 1, -1, -1)))
