import numpy as np

N, M = map(int, input().split())
A = list(map(int, input().split()))
INF = 10**9
keep = np.full(M + 1, INF)
cut = np.full(M + 1, INF)
keep[0] = 0  # 最初は「消していない」状態
for a in A:
    best = np.minimum(keep, cut)
    cut = np.minimum(cut, keep + 1)
    keep = np.full(M + 1, INF)
    if a <= M:
        keep[a:] = best[:M + 1 - a]
ans = np.minimum(keep, cut)[1:]
ans[ans >= INF] = -1
print("\n".join(map(str, ans.tolist())))
