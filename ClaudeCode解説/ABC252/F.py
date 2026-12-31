from heapq import heapify, heappush, heappop

N, L = map(int, input().split())
breads = list(map(int, input().split()))
rest = L - sum(breads)
if rest > 0:
    breads.append(rest)
heapify(breads)
cost = 0
while len(breads) > 1:
    x = heappop(breads) + heappop(breads)
    cost += x
    heappush(breads, x)
print(cost)
