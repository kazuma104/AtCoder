from heapq import heappush, heappop

N = int(input())
P = list(map(int, input().split()))
heap = []
ans = 0
for p in P:
    heappush(heap, p)
    if heap[0] < p:
        ans += p - heappop(heap)
        heappush(heap, p)  # 後で「やっぱり売らない」とできるように
print(ans)
