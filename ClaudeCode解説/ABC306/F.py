import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M = data[:2].tolist()
order = np.argsort(data[2:], kind="stable")
row = (order // M).astype(np.int16)  # 小さい順に見たときの、集合の番号
ans = N * (N - 1) // 2 * (M * (M + 1) // 2)
for b in range(13, -1, -1):
    # row は、b+1 より上のビットの順に並んでいる
    group = row >> (b + 1)
    bit = (row >> b) & 1
    ones = np.concatenate([[0], np.cumsum(bit, dtype=np.int64)])
    start = np.flatnonzero(np.r_[True, group[1:] != group[:-1]])
    size = np.diff(np.r_[start, len(row)])
    before = ones[:-1] - np.repeat(ones[start], size)  # 同じグループで前にある 1 の個数
    ans += int(before[bit == 0].sum())
    row = row[np.argsort(row >> b, kind="stable")]
print(ans)
