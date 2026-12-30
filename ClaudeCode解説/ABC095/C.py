A, B, C, X, Y = map(int, input().split())
print(min(
    2 * C * k + A * max(0, X - k) + B * max(0, Y - k)
    for k in range(max(X, Y) + 1)
))
