import numpy as np

N = int(input())
A = [0] + list(map(int, input().split()))
B = [0] * N  # B[n] = 平日が n 日続くときの生産量
for n in range(1, N):
    B[n] = B[n - 1] + A[(n + 1) // 2]
B = np.array(B, dtype=np.int64)
dp = np.zeros(N + 1, dtype=np.int64)
for x in range(1, N + 1):
    # 最後のかたまりの長さが l = 1, 2, …, x
    dp[x] = (dp[:x][::-1] + B[:x]).max()
print(dp[N])
