from heapq import heapify, heapreplace, heappop

N = int(input())
A = [-int(x) for x in input().split()]  # マイナスにして、大きい順に取り出す
B = [-int(x) for x in input().split()]
heapify(A)
heapify(B)
ans = 0
while A:
    a, b = -A[0], -B[0]
    if a == b:
        heappop(A)
        heappop(B)
    elif a > b:
        heapreplace(A, -(a // 2))
        ans += 1
    elif b % 2 == 0:
        heapreplace(B, -(b // 2))
        ans += 1
    else:
        ans = -1
        break
print(ans)
