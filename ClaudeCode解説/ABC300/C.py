H, W = map(int, input().split())
C = [input() for _ in range(H)]


def black(i, j):
    return 0 <= i < H and 0 <= j < W and C[i][j] == "#"


count = [0] * (min(H, W) + 1)
for i in range(H):
    for j in range(W):
        if black(i, j):
            n = 0
            while all(black(i + a * (n + 1), j + b * (n + 1)) for a in (1, -1) for b in (1, -1)):
                n += 1
            count[n] += 1
print(*count[1:])
