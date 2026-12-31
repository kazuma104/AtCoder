import numpy as np

MOD = 998244353
N, M = map(int, input().split())
A = [int(a) - 1 for a in input().split()]
incoming = [0] * N
for a in A:
    incoming[a] += 1
dp = np.ones((N, M), dtype=np.int64)
stack = [v for v in range(N) if incoming[v] == 0]
done = [False] * N
while stack:
    v = stack.pop()
    done[v] = True
    a = A[v]
    dp[a] = dp[a] * (np.cumsum(dp[v]) % MOD) % MOD
    incoming[a] -= 1
    if incoming[a] == 0:
        stack.append(a)
ans = 1
for v in range(N):
    if not done[v]:  # 輪の頂点
        total = np.ones(M, dtype=np.int64)
        while not done[v]:
            done[v] = True
            total = total * dp[v] % MOD
            v = A[v]
        ans = ans * (int(total.sum()) % MOD) % MOD
print(ans)
