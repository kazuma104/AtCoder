X, Y, Z = map(int, input().split())
print("Yes" if any(X + t == Z * (Y + t) for t in range(101)) else "No")
