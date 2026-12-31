H, W = map(int, input().split())
P = []
for i in range(H):
    S = input()
    for j in range(W):
        if S[j] == "o":
            P.append((i, j))
(a, b), (c, d) = P
print(abs(a - c) + abs(b - d))
