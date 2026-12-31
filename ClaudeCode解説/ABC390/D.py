import numpy as np

N = int(input())
A = list(map(int, input().split()))
total = [0] * (1 << N)
for S in range(1, 1 << N):
    low = S & -S
    total[S] = total[S ^ low] + A[low.bit_length() - 1]
f = [np.zeros(1, dtype=np.int64)] + [None] * ((1 << N) - 1)
full = (1 << N) - 1
for S in range(1, 1 << N):
    if S >> N - 1 and S != full:
        continue  # 最後の袋を含むものは、全体だけでよい
    top = 1 << S.bit_length() - 1
    rest = S ^ top
    parts = []
    T = rest
    while True:  # rest の部分集合 T を全部試す
        parts.append(f[rest ^ T] ^ total[T | top])
        if T == 0:
            break
        T = (T - 1) & rest
    f[S] = np.concatenate(parts)
result = np.sort(f[full])
print(1 + int((result[1:] != result[:-1]).sum()))
