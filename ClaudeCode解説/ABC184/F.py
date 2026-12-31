import numpy as np

N, T = map(int, input().split())
A = list(map(int, input().split()))


def all_sums(numbers):
    sums = np.zeros(1, dtype=np.int64)
    for a in numbers:
        sums = np.concatenate([sums, sums + a])
        sums = sums[sums <= T]
    return sums


first = all_sums(A[:N // 2])
second = np.sort(all_sums(A[N // 2:]))
# T - x 以下で一番大きいものの位置
place = np.searchsorted(second, T - first, side="right") - 1
print(int((first + second[place]).max()))
