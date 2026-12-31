H, W = map(int, input().split())
A = []
for _ in range(H):
    A += map(int, input().split())
print(sum(A) - min(A) * H * W)
