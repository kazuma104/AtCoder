import numpy as np

N = int(input())
A = list(map(int, input().split()))
children = sorted(((a, x) for x, a in enumerate(A)), reverse=True)

dp = np.zeros(1, dtype=np.int64)
for i, (a, x) in enumerate(children):
    left = np.arange(i + 1)  # 左に置いた人数
    new = np.zeros(i + 2, dtype=np.int64)
    new[1:] = dp + a * np.abs(x - left)  # 左に置く
    right_place = N - 1 - (i - left)
    new[:-1] = np.maximum(new[:-1], dp + a * np.abs(x - right_place))  # 右に置く
    dp = new
print(int(dp.max()))
