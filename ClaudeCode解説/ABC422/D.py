N, K = map(int, input().split())
B = [K]
for _ in range(N):
    B = [y for x in B for y in (x // 2, x - x // 2)]
print(0 if K % (1 << N) == 0 else 1)
print(" ".join(map(str, B)))
