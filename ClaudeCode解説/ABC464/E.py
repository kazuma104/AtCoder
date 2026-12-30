import sys
import numpy as np

data = sys.stdin.buffer.read().split()
H, W, Q = int(data[0]), int(data[1]), int(data[2])
last = np.zeros((H, W), dtype=np.int64)
R = np.array(data[3::3], dtype=np.int64) - 1
C = np.array(data[4::3], dtype=np.int64) - 1
np.maximum.at(last, (R, C), np.arange(1, Q + 1))
last = np.maximum.accumulate(last[::-1], axis=0)[::-1]
last = np.maximum.accumulate(last[:, ::-1], axis=1)[:, ::-1]
letters = np.frombuffer(b"A" + b"".join(data[5::3]), dtype=np.uint8)
for row in letters[last]:
    print(row.tobytes().decode())
