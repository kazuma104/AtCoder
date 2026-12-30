N, K = map(int, input().split())
A = list(map(int, input().split()))
seen = {}  # 余り → 初めて出た回数
X = [0]
while len(X) <= K:
    r = X[-1] % N
    if r in seen:
        break
    seen[r] = len(X) - 1
    X.append(X[-1] + A[r])

if len(X) > K:
    print(X[K])
else:
    s = seen[X[-1] % N]
    t = len(X) - 1
    laps, rest = divmod(K - s, t - s)
    print(X[s + rest] + laps * (X[t] - X[s]))
