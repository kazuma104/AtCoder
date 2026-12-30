N, K = map(int, input().split())
MOD = 10**9
A = [1] * K
s = K % MOD
for i in range(K, N + 1):
    A.append(s)
    s = (s + s - A[i - K]) % MOD
print(A[N])
