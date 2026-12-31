N, M = map(int, input().split())
A = set(map(int, input().split()))
X = [i for i in range(1, N + 1) if i not in A]
print(len(X))
print(*X)
