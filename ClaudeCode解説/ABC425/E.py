import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    T, M = data[0], data[1]
    TOP = 5000
    table = np.zeros((TOP + 1, TOP + 1), dtype=np.int32)
    table[0, 0] = 1 % M
    for n in range(1, TOP + 1):
        row = table[n]
        row[1:n + 1] = table[n - 1, :n]
        row[:n] += table[n - 1, :n]
        row[row >= M] -= M
    p = 2
    ns, ks = [], []  # 必要な二項係数を集める
    ends = []
    for _ in range(T):
        N = data[p]
        s = 0
        for c in data[p + 1:p + 1 + N]:
            s += c
            ns.append(s)
            ks.append(c)
        ends.append(len(ns))
        p += 1 + N
    values = table[ns, ks].tolist()
    start = 0
    for end in ends:
        ans = 1 % M
        for v in values[start:end]:
            ans = ans * v % M
        start = end
        print(ans)


main()
