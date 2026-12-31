import numpy as np

N, M = map(int, input().split())
P = np.array(input().split(), dtype=np.int64)


def buy(x):  # x 円以下のものを全部買うときの (個数, 値段)
    k = (x // P + 1) // 2
    if (k.astype(float) ** 2 * P).sum() > 2e18:
        return 0, 2 * 10**18
    return int(k.sum()), int((k * k * P).sum())


low, high = 0, 10**15
while high - low > 1:
    x = (low + high) // 2
    if buy(x)[1] <= M:
        low = x
    else:
        high = x
count, price = buy(low)
print(count + (M - price) // (low + 1))
