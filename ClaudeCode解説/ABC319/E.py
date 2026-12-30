import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, X, Y = data[:3].tolist()
P = data[3:1 + 2 * N:2].tolist()
T = data[4:1 + 2 * N:2].tolist()
q = data[2 + 2 * N:]
time = np.arange(840)
for p, t in zip(P, T):
    time = -(-time // p) * p + t  # p の倍数に切り上げてから、t 分乗る
wait = time - np.arange(840)  # バス停 1 から N までにかかる時間
start = q + X
print("\n".join(map(str, (start + wait[start % 840] + Y).tolist())))
