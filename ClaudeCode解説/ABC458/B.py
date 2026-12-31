H, W = map(int, input().split())
for i in range(H):
    print(*[(i > 0) + (i < H - 1) + (j > 0) + (j < W - 1) for j in range(W)])
