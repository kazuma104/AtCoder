N, K = map(int, input().split())
A = list(map(int, input().split()))
base, extra = divmod(K, N)
border = sorted(A)[extra - 1] if extra > 0 else 0
for a in A:
    print(base + 1 if a <= border else base)
