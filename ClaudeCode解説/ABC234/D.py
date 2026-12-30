from heapq import heapify, heappushpop

N, K = map(int, input().split())
P = list(map(int, input().split()))
heap = P[:K]
heapify(heap)
answer = [heap[0]]
for p in P[K:]:
    heappushpop(heap, p)  # 入れてから、最小を取り出す
    answer.append(heap[0])
print("\n".join(map(str, answer)))
