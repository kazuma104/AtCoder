import numpy as np

N = int(input())
P = list(map(int, input().split()))
MOD = 998244353
values = np.array(P + [0, 0])  # 長さをそろえるため、後ろに 0 を付ける
f = np.zeros((N + 2, N + 2), dtype=np.int64)
for i in range(N + 2):
    f[i, i] = 1
for l in range(N - 1, 0, -1):
    larger = values > P[l]  # 次の兄弟の根にできるか
    first = f[l + 1] * larger % MOD  # k で切る（P[k] > P[l]）
    for r in range(l + 1, N + 1):
        total = int((first[l + 1:r] * f[l + 1:r, r] % MOD).sum())
        total += int(f[l + 1, r])  # k = r（兄弟はもういない）
        f[l, r] = total % MOD
print(int(f[1, N]))
