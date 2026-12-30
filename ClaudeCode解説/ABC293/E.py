A, X, M = map(int, input().split())
if A == 1:
    print(X % M)
else:
    big = M * (A - 1)
    print((pow(A, X, big) - 1) % big // (A - 1))
