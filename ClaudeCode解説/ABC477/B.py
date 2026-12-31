N, D = map(int, input().split())
X = list(map(int, input().split()))
P = [i + 1 for i in range(N)
     if all(abs(X[i] - X[j]) >= D for j in range(N) if j != i)]
print(len(P))
print(*P)
