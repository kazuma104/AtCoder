from heapq import heappush, heappop

N, M = map(int, input().split())
P = sorted(map(int, input().split()))
L = list(map(int, input().split()))
D = list(map(int, input().split()))
coupons = sorted(zip(L, D), reverse=True)
usable = []
total = sum(P)
for p in P:
    while coupons and coupons[-1][0] <= p:
        heappush(usable, -coupons.pop()[1])
    if usable:
        total += heappop(usable)
print(total)
