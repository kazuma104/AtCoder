N, K, X = input().split()
A = input().split()
K = int(K)
print(*A[:K], X, *A[K:])
