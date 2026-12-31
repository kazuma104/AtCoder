import sys
import random
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N = int(data[0])
X, Y = data[1::2].copy(), data[2::2].copy()
for _ in range(100):
    i, j = random.sample(range(N), 2)
    a = int(Y[j] - Y[i])
    b = int(X[i] - X[j])
    c = -(a * int(X[i]) + b * int(Y[i]))
    if 2 * int(np.count_nonzero(a * X + b * Y == -c)) > N:
        print("Yes")
        print(a, b, c)
        break
else:
    print("No")
