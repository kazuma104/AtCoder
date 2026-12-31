import numpy as np

N, D = map(int, input().split())
MOD = 998244353
points = np.array([list(map(int, input().split())) for _ in range(N)], dtype=np.int64)
X, Y = points.T
Z = X - Y


def window(values):  # w[i][p]: i を一番小さい点としたとき、点 p が範囲に入るか
    place = np.empty(N, dtype=np.int64)
    place[np.argsort(values, kind="stable")] = np.arange(N)
    return (place[None, :] >= place[:, None]) & (values[None, :] - values[:, None] <= D)


order = np.argsort(Z, kind="stable")
X, Y, Z = X[order], Y[order], Z[order]  # 点を z の順に並べる
in_x, in_y = window(X), window(Y)
end = np.searchsorted(Z, Z + D, side="right")  # k の範囲は [k, end[k])

power = np.ones(N + 1, dtype=np.int64)
for i in range(1, N + 1):
    power[i] = power[i - 1] * 2 % MOD
index = np.arange(N)
ans = 0
for i in range(N):
    both = in_x[i] & in_y  # both[j][p]
    total = np.zeros((N, N + 1), dtype=np.int64)
    total[:, 1:] = np.cumsum(both, axis=1)
    count = total[:, end] - total[:, :-1]  # count[j][k]
    ok = both & both[:, i][:, None] & both[index, index][:, None]  # i, j, k が x, y の範囲に入る
    ok &= (index <= i) & (i < end)  # i が z の範囲に入る
    ok &= (index[None, :] <= index[:, None]) & (index[:, None] < end[None, :])  # j も
    j, k = np.nonzero(ok)
    different = 1 + (j != i) + ((k != i) & (k != j))
    ans += int(power[count[j, k] - different].sum())
print(ans % MOD)
