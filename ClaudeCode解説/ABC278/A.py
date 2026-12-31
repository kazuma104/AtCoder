N, K = map(int, input().split())
A = input().split() + ["0"] * K
print(*A[K:])
