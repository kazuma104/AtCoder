S, A, B, X = map(int, input().split())
q, r = divmod(X, A + B)
print(S * (q * A + min(r, A)))
