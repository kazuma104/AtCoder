from heapq import heapify, heapreplace

N = int(input())
A = list(map(int, input().split()))
total = sum(A)
heap = [(3 * a, a) for a in A]  # (次に増やすときの費用, A)
heapify(heap)
for _ in range(N - 2):
    cost, a = heap[0]
    total += cost
    heapreplace(heap, (cost + 2 * a, a))
print(total)
