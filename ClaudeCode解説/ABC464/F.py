import numpy as np

MOD = 998244353
N, X = map(int, input().split())
A = list(map(int, input().split()))


def subsets(B):  # 全部の選び方の（合計、個数）
    s = np.zeros(1, dtype=np.int64)
    k = np.zeros(1, dtype=np.int64)
    for b in B:
        s = np.concatenate((s, s + b))
        k = np.concatenate((k, k + 1))
    return s, k


h = N // 2
s1, k1 = subsets(A[:h])
s2, k2 = subsets(A[h:])
order = np.argsort(s1)
s1, k1 = s1[order], k1[order]
order = np.argsort(k2, kind="stable")  # 右は個数の順に並べておく
s2, k2 = s2[order], k2[order]
start = np.searchsorted(k2, np.arange(N - h + 1))
place = np.searchsorted(s1, X - s2, "left")  # 合計が X より小さくなる左の個数
r1, r2 = s1 % MOD, s2 % MOD
count = [0] * (N + 1)
total = [0] * (N + 1)
for i in range(h + 1):
    mask = k1 == i
    c = np.concatenate(([0], np.cumsum(mask)))[place]
    t = np.concatenate(([0], np.cumsum(r1 * mask)))[place] % MOD
    t = (t + c * r2) % MOD
    c = np.add.reduceat(c, start).tolist()
    t = np.add.reduceat(t, start).tolist()
    for j in range(N - h + 1):
        count[i + j] += c[j]
        total[i + j] += t[j]
everything = sum(A)
ans = 0
comb = 1  # C(N, k)
for k in range(N):
    x = everything * count[k] - total[k]
    ans += x * pow(comb * (N - k), -1, MOD)
    comb = comb * (N - k) // (k + 1)
print(ans % MOD)
