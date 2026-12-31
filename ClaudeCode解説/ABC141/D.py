from heapq import heapify, heapreplace

N, M = map(int, input().split())
heap = [-int(a) for a in input().split()]
heapify(heap)
for _ in range(M):
    largest = -heap[0]
    heapreplace(heap, -(largest // 2))
print(-sum(heap))
