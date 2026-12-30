H, W = map(int, input().split())
A = []
for _ in range(H):
    A += list(map(int, input().split()))
total = 0
for a in A:
    total ^= a
best = 0


def dfs(i, used, value):  # used は、もう置かれているマスの集合
    global best
    if i == H * W:
        best = max(best, value)
        return
    dfs(i + 1, used, value)
    if used >> i & 1:
        return
    if i % W < W - 1 and not used >> (i + 1) & 1:
        dfs(i + 1, used | 1 << (i + 1), value ^ A[i] ^ A[i + 1])
    if i + W < H * W:
        dfs(i + 1, used | 1 << (i + W), value ^ A[i] ^ A[i + W])


dfs(0, 0, total)
print(best)
