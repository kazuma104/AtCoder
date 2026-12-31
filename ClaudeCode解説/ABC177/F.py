import sys
from heapq import heapify, heappush, heappop
input = sys.stdin.readline

H, W = map(int, input().split())
alive = bytearray([0]) + bytearray([1]) * W + bytearray([0, 0])  # 人のいる列
start = list(range(W + 2))  # その列の人の出発点
heap = [(0, c) for c in range(1, W + 1)]  # (横の移動, 列)
heapify(heap)

for k in range(1, H + 1):
    a, b = map(int, input().split())
    last = 0
    c = alive.find(1, a, b + 1)
    while c != -1:
        alive[c] = 0
        last = c
        c = alive.find(1, c + 1, b + 1)
    if last > 0 and b + 1 <= W and not alive[b + 1]:
        # 一番右にいた人が、出発点も一番右
        alive[b + 1] = 1
        start[b + 1] = start[last]
        heappush(heap, (b + 1 - start[last], b + 1))

    while heap and not (alive[heap[0][1]] and heap[0][0] == heap[0][1] - start[heap[0][1]]):
        heappop(heap)
    print(heap[0][0] + k if heap else -1)
