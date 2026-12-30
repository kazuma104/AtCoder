H, W = map(int, input().split())
S = [input() for _ in range(H)]
corners = 0
for i in range(H - 1):
    for j in range(W - 1):
        black = (S[i][j:j + 2] + S[i + 1][j:j + 2]).count("#")
        if black == 1 or black == 3:
            corners += 1
print(corners)
