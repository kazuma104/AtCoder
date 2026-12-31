H, W = map(int, input().split())
x, y = map(int, input().split())
C = [input() for _ in range(H)]
D = {"L": (0, -1), "R": (0, 1), "U": (-1, 0), "D": (1, 0)}
x -= 1
y -= 1
for c in input():
    a = x + D[c][0]
    b = y + D[c][1]
    if 0 <= a < H and 0 <= b < W and C[a][b] == ".":
        x, y = a, b
print(x + 1, y + 1)
