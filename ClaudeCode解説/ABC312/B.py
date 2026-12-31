T = ["###.?????"] * 3 + ["....?????", "?????????", "?????...."] + ["?????.###"] * 3
N, M = map(int, input().split())
S = [input() for _ in range(N)]
for i in range(N - 8):
    for j in range(M - 8):
        if all(T[a][b] == "?" or T[a][b] == S[i + a][j + b]
               for a in range(9) for b in range(9)):
            print(i + 1, j + 1)
