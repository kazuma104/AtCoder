H, W = map(int, input().split())
A = [input().split() for _ in range(H)]
for col in zip(*A):
    print(*col)
