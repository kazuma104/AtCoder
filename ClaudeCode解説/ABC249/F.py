import sys
from heapq import heappush, heappop
input = sys.stdin.readline

N, K = map(int, input().split())
operations = [(1, 0)] + [tuple(map(int, input().split())) for _ in range(N)]
best = -10**18
total = 0
ignored = []  # 無視する足し算。損の小さい（0 に近い）ものから取り出す
for t, y in reversed(operations):
    if t == 1:
        best = max(best, y + total)
        K -= 1  # この代入を無視して、先へ進む
        if K < 0:
            break
    elif y >= 0:
        total += y
    else:
        heappush(ignored, -y)
    if len(ignored) > K:
        total -= heappop(ignored)
print(best)
