N = int(input())
A = list(map(int, input().split()))

mod = 10**9+7
Sum = sum(A)
result = 0
for i in range(N):
    Sum -= A[i]
    result += A[i]*Sum % mod

print(result%mod)