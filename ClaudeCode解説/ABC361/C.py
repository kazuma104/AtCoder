N, K = map(int, input().split())
A = sorted(map(int, input().split()))
keep = N - K
print(min(A[i + keep - 1] - A[i] for i in range(K + 1)))
