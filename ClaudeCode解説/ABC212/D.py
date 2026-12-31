import sys
from heapq import heappush, heappop
input = sys.stdin.readline

heap = []
add = 0
for _ in range(int(input())):
    query = list(map(int, input().split()))
    if query[0] == 1:
        heappush(heap, query[1] - add)
    elif query[0] == 2:
        add += query[1]
    else:
        print(heappop(heap) + add)
