N = int(input())
print("Yes" if any(a * b == N for a in range(1, 10) for b in range(1, 10)) else "No")
