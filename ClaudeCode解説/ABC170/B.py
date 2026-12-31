X, Y = map(int, input().split())
print("Yes" if any(2 * a + 4 * (X - a) == Y for a in range(X + 1)) else "No")
