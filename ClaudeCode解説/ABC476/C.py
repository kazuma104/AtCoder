from heapq import heapify, heappushpop

N = int(input())
A = list(map(int, input().split()))
top = A[:3]
heapify(top)
out = [top[0]]
for a in A[3:]:
    heappushpop(top, a)
    out.append(top[0])
print("\n".join(map(str, out)))
