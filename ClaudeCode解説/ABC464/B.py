H, W = map(int, input().split())
C = [input() for _ in range(H)]
P = [(i, j) for i in range(H) for j in range(W) if C[i][j] == "#"]
a = min(i for i, j in P)
b = max(i for i, j in P)
c = min(j for i, j in P)
d = max(j for i, j in P)
for r in C[a:b + 1]:
    print(r[c:d + 1])
