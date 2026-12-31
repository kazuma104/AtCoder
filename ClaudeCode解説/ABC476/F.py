import numpy as np

N, M = map(int, input().split())
A = np.array(input().split(), dtype=np.int64)
B = np.array(input().split(), dtype=np.int64)
people = A[:, None] * B % M
i = np.arange(N)[:, None]
j = np.arange(N)
number = np.arange(2 * N - 1)


def spread(place):  # 場所ごとの、全員の距離の合計
    count = np.bincount(place.ravel(), people.ravel(), 2 * N - 1).astype(np.int64)
    return np.array([(count * np.abs(number - s)).sum() for s in range(2 * N - 1)])


u = i + j
v = i - j + N - 1
total = (spread(u)[u] + spread(v)[v]) // 2
print(np.bitwise_xor.reduce((total + i * N + j).ravel()))
