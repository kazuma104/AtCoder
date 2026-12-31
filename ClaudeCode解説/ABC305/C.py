H, W = map(int, input().split())
S = [input() for _ in range(H)]
cookies = [(i, j) for i in range(H) for j in range(W) if S[i][j] == "#"]
top = min(i for i, j in cookies)
bottom = max(i for i, j in cookies)
left = min(j for i, j in cookies)
right = max(j for i, j in cookies)
for i in range(top, bottom + 1):
    for j in range(left, right + 1):
        if S[i][j] == ".":
            print(i + 1, j + 1)
