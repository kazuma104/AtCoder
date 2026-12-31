import sys
import numpy as np
input = sys.stdin.readline

k, q = map(int, input().split())
D = np.array(input().split(), dtype=np.int64)
for _ in range(q):
    n, x, m = map(int, input().split())
    steps = n - 1
    loops, rest = divmod(steps, k)  # 何周と、半端な歩数
    d = D % m
    zero = loops * int((d == 0).sum()) + int((d[:rest] == 0).sum())
    last = x % m + loops * int(d.sum()) + int(d[:rest].sum())
    print(steps - zero - last // m)
