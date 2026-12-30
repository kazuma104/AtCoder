import numpy as np

N = int(input())
D = list(map(int, input().split()))
L1, C1, K1 = map(int, input().split())
L2, C2, K2 = map(int, input().split())
INF = 10**9
dp = np.full(K1 + 1, INF, dtype=np.int64)
dp[0] = 0
for d in D:
    new = np.full(K1 + 1, INF, dtype=np.int64)
    for a in range(K1 + 1):
        rest = max(0, d - a * L1)
        need = -(-rest // L2)
        np.minimum(new[a:], dp[:K1 + 1 - a] + need, out=new[a:])
        if rest == 0:
            break
    dp = new
ok = dp <= K2
if ok.any():
    print(int((np.arange(K1 + 1) * C1 + dp * C2)[ok].min()))
else:
    print(-1)
