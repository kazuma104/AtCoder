import sys
from heapq import heapify, heapreplace
import numpy as np
input = sys.stdin.readline

N, W = map(int, input().split())
groups = [[] for _ in range(W + 1)]
for _ in range(N):
    w, v = map(int, input().split())
    groups[w].append(-(v - 1))  # 1 個目の得（大きい順に取り出すため、マイナスにする）
dp = np.zeros(W + 1, dtype=np.int64)
for w in range(1, W + 1):
    heap = groups[w]
    if not heap:
        continue
    heapify(heap)
    new = dp.copy()
    total = 0
    for n in range(1, W // w + 1):
        gain = -heap[0]
        if gain <= 0:
            break
        total += gain
        heapreplace(heap, -(gain - 2))
        np.maximum(new[n * w:], dp[:W + 1 - n * w] + total, out=new[n * w:])
    dp = new
print(dp.max())
