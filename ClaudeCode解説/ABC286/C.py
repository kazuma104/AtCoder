import numpy as np

N, A, B = map(int, input().split())
S = np.frombuffer(input().encode(), dtype=np.uint8)
S = np.concatenate([S, S])
ans = 10**18
for k in range(N):
    front = S[k:k + N // 2]
    back = S[k + N - N // 2:k + N][::-1]
    different = int(np.count_nonzero(front != back))
    ans = min(ans, k * A + different * B)
print(ans)
