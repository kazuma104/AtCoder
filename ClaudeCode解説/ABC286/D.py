N, X = map(int, input().split())
can = 1  # 0 円は払える
for _ in range(N):
    a, b = map(int, input().split())
    for _ in range(b):
        can |= can << a
print("Yes" if can >> X & 1 else "No")
