H, W = map(int, input().split())
S = [input() for _ in range(H)]
T = [input() for _ in range(H)]
columns_s = sorted("".join(c) for c in zip(*S))
columns_t = sorted("".join(c) for c in zip(*T))
print("Yes" if columns_s == columns_t else "No")
