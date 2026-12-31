N, K = map(int, input().split())
A = input().split()
print(*A[-K:], *A[:-K])
