import numpy as np

N = int(input())
X = np.array(input().split(), dtype=np.int64)
L = np.array(input().split(), dtype=np.int64)
points = np.unique(np.concatenate([
    (X[:, None] - L).ravel(),
    (X[:, None] + L + 1).ravel(),
]))
ok = []
for i in range(0, len(points), 10000):
    distance = np.sort(abs(points[i:i + 10000, None] - X), axis=1)
    ok += (distance <= L).all(axis=1).tolist()
points = points.tolist()
print(sum(points[i + 1] - points[i] for i in range(len(points) - 1) if ok[i]))
