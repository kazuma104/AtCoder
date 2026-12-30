import sys
from heapq import heappush, heappop
input = sys.stdin.readline

count = {}
smallest = []
largest = []
for _ in range(int(input())):
    query = list(map(int, input().split()))
    if query[0] == 1:
        x = query[1]
        if count.get(x, 0) == 0:
            heappush(smallest, x)
            heappush(largest, -x)
        count[x] = count.get(x, 0) + 1
    elif query[0] == 2:
        x, c = query[1], query[2]
        count[x] = max(0, count.get(x, 0) - c)
    else:
        while count[smallest[0]] == 0:  # もういない数を捨てる
            heappop(smallest)
        while count[-largest[0]] == 0:
            heappop(largest)
        print(-largest[0] - smallest[0])
