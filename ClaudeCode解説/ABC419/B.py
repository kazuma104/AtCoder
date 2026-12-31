from heapq import heappush, heappop

h = []
for _ in range(int(input())):
    q = input().split()
    if q[0] == "1":
        heappush(h, int(q[1]))
    else:
        print(heappop(h))
