import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    items = sorted(zip(data[1::2], data[2::2]))
    N = len(items)
    heap = []
    i = 0
    t = 0
    ans = 0
    while i < N or heap:
        if not heap:
            t = max(t, items[i][0])
        while i < N and items[i][0] <= t:
            heappush(heap, items[i][0] + items[i][1])
            i += 1
        while heap and heap[0] < t:
            heappop(heap)
        if heap:
            heappop(heap)
            ans += 1
            t += 1
    print(ans)


main()
