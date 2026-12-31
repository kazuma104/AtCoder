H, W, X, Y = map(int, input().split())
S = [input() for _ in range(H)]
x = X - 1
y = Y - 1
D = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
seen = set()
for c in input():
    a = x + D[c][0]
    b = y + D[c][1]
    if S[a][b] != "#":
        x, y = a, b
        if S[x][y] == "@":
            seen.add((x, y))
print(x + 1, y + 1, len(seen))
