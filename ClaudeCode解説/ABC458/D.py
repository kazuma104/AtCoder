import sys
from heapq import heappush, heappop, heappushpop

data = list(map(int, sys.stdin.buffer.read().split()))
low = [-data[0]]  # 一番大きいものを取り出すため、マイナスにして入れる
high = []
out = []
for x in data[2:]:
    heappush(high, -heappushpop(low, -x))
    if len(high) == len(low) + 1:
        heappush(low, -heappop(high))
        out.append(-low[0])
print("\n".join(map(str, out)))
