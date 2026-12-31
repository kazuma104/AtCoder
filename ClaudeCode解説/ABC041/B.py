A, B, C = map(int, input().split())
print(A * B % (10**9 + 7) * C % (10**9 + 7))
