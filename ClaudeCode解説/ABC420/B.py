N, M = map(int, input().split())
S = [input() for _ in range(N)]
p = [0] * N
for j in range(M):
    y = sum(S[i][j] == "1" for i in range(N))
    x = N - y
    win = "0" if x < y else "1"
    for i in range(N):
        if x == 0 or y == 0 or S[i][j] == win:
            p[i] += 1
m = max(p)
print(*[i + 1 for i in range(N) if p[i] == m])
