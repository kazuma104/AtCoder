N, M = map(int, input().split())
X = sorted(map(int, input().split()))
gaps = sorted(b - a for a, b in zip(X, X[1:]))
print(sum(gaps[:max(0, M - N)]))
