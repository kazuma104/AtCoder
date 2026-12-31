import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.float64)
q = data[1:].reshape(-1, 8).T
ts, tg, as_, ag = q[0:2], q[2:4], q[4:6], q[6:8]
lt = np.hypot(*(tg - ts))  # 歩く長さ（かかる時間）
la = np.hypot(*(ag - as_))
t1 = np.minimum(lt, la)
t2 = np.maximum(lt, la)


def place(start, goal, length, t):  # 時刻 t の場所
    return start + (goal - start) * np.minimum(t / length, 1.0)


def difference(t):
    return place(as_, ag, la, t) - place(ts, tg, lt, t)


def distance(P, Q):  # 原点と、線分 PQ の距離
    d = Q - P
    square = (d * d).sum(axis=0)
    s = np.where(square > 1e-18, -(P * d).sum(axis=0) / np.maximum(square, 1e-18), 0.0)
    s = np.clip(s, 0.0, 1.0)
    return np.hypot(*(P + s * d))


p0, p1, p2 = difference(np.zeros_like(t1)), difference(t1), difference(t2)
ans = np.minimum(distance(p0, p1), distance(p1, p2))
print("\n".join(["%.10f" % x for x in ans.tolist()]))
