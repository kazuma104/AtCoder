X, Y, L, R, A, B = map(int, input().split())
print(sum(X if L <= h < R else Y for h in range(A, B)))
