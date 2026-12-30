import sys
from heapq import heappush, heappop

data = list(map(int, sys.stdin.buffer.read().split()))
trees = []
out = []
for i in range(1, len(data), 2):
    if data[i] == 1:
        heappush(trees, data[i + 1])
    else:
        while trees and trees[0] <= data[i + 1]:
            heappop(trees)
    out.append(len(trees))
print("\n".join(map(str, out)))
