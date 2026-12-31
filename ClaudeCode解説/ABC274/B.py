H, W = map(int, input().split())
C = [input() for _ in range(H)]
print(*[col.count("#") for col in zip(*C)])
