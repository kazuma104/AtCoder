H, W = map(int, input().split())
S = [input() for _ in range(H)]
T = "snuke"
for i in range(H):
    for j in range(W):
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                P = [(i + dx * k, j + dy * k) for k in range(5)]
                if all(0 <= x < H and 0 <= y < W and S[x][y] == T[k]
                       for k, (x, y) in enumerate(P)):
                    for x, y in P:
                        print(x + 1, y + 1)
