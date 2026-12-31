a, b, c = sorted(map(int, input().split()))
print("Yes" if a == b == c or a + b == c else "No")
