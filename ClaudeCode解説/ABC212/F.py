import sys
import numpy as np
from bisect import bisect_left

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M, Q = data[:3].tolist()
buses = data[3:3 + 4 * M].reshape(M, 4)
asks = data[3 + 4 * M:].reshape(Q, 3)
buses = buses[np.argsort(buses[:, 2])]  # 出発の順

leave = [[] for _ in range(N + 1)]  # 都市ごとの、出発の時刻
number = [[] for _ in range(N + 1)]  # 都市ごとの、バスの番号
for i, (a, s) in enumerate(zip(buses[:, 0].tolist(), buses[:, 2].tolist())):
    leave[a].append(s)
    number[a].append(i)


def first_bus(city, time):
    # city を time 以降に出る最初のバス。なければ番号 M
    i = bisect_left(leave[city], time)
    return number[city][i] if i < len(leave[city]) else M


step = [first_bus(b, t) for b, t in zip(buses[:, 1].tolist(), buses[:, 3].tolist())]
table = [np.array(step + [M])]
for _ in range(16):
    table.append(table[-1][table[-1]])
S = np.append(buses[:, 2], 10**18)  # 番号 M は、永遠に来ないバス

Y, Z = asks[:, 1], asks[:, 2]
now = np.array([first_bus(y, x) for x, y in zip(asks[:, 0].tolist(), Y.tolist())])
stay = S[now] >= Z  # 1本も乗らない
for jump in reversed(table):
    to = jump[now]
    now = np.where(S[to] < Z, to, now)

buses = buses.tolist()
out = []
for i, y, z, s in zip(now.tolist(), Y.tolist(), Z.tolist(), stay.tolist()):
    if s:
        out.append(str(y))
    else:
        a, b, _, t = buses[i]
        out.append(f"{a} {b}" if z <= t else str(b))
print("\n".join(out))
