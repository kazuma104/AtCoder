a, b, c, d = map(int, input().split())
direct = abs(a - c) <= d
via_b = abs(a - b) <= d and abs(b - c) <= d
print("Yes" if direct or via_b else "No")
