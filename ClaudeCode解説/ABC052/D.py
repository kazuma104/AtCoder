N, A, B = map(int, input().split())
X = list(map(int, input().split()))
print(sum(min(A * (q - p), B) for p, q in zip(X, X[1:])))
