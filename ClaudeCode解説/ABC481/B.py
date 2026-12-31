N, K = map(int, input().split())
A = list(map(int, input().split()))
ans = A.count(K)
for i in range(N - 1):
    if min(A[i], A[i + 1]) < K < max(A[i], A[i + 1]):
        ans += 1
print(ans)
