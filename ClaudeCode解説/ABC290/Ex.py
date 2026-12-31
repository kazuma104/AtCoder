import numpy as np

N, M = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
INF = 10**17
# (置く順番を決める値, 重み, 種類)
dogs = sorted((a, a, 0) for a in A)
cats = sorted((b, b, 1) for b in B)
if N % 2 == 1:  # 奇数匹なら、一番重いものは真ん中（最後に置く）
    dogs[-1] = (INF, dogs[-1][1], 0)
if M % 2 == 1:
    cats[-1] = (INF, cats[-1][1], 1)
animals = sorted(dogs + cats)
dp = np.full((N + 1, M + 1), INF, dtype=np.int64)
dp[0, 0] = 0
left_dogs = np.arange(N + 1)[:, None]  # 左に置いた犬の数
left_cats = np.arange(M + 1)[None, :]  # 左に置いた猫の数
i = j = 0  # 今までに置いた犬と猫の数
for _, weight, kind in animals:
    if kind == 0:
        new = dp + weight * abs(M - 2 * (j - left_cats))  # 右に置く
        left = dp + weight * abs(M - 2 * left_cats)  # 左に置く
        new[1:] = np.minimum(new[1:], left[:-1])
        i += 1
    else:
        new = dp + weight * abs(N - 2 * (i - left_dogs))
        left = dp + weight * abs(N - 2 * left_dogs)
        new[:, 1:] = np.minimum(new[:, 1:], left[:, :-1])
        j += 1
    dp = np.minimum(new, INF)
print(dp.min())
