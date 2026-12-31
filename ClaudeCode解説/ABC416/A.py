N, L, R = map(int, input().split())
print("No" if "x" in input()[L - 1:R] else "Yes")
