H, W, K = map(int, input().split())
c = [input() for _ in range(H)]

count = 0
for rows in range(1 << H):
    for cols in range(1 << W):
        black = 0
        for i in range(H):
            for j in range(W):
                if not rows >> i & 1 and not cols >> j & 1 and c[i][j] == "#":
                    black += 1
        if black == K:
            count += 1
print(count)
