import sys
from heapq import heappush, heappushpop
input = sys.stdin.readline

for _ in range(int(input())):
    N, K = map(int, input().split())
    A = list(map(int, input().split()))
    B = list(map(int, input().split()))
    heap = []  # 選んだ B（マイナスにして、大きい順に取り出す）
    total = 0
    best = 10**18
    for a, b in sorted(zip(A, B)):
        total += b
        if len(heap) < K:
            heappush(heap, -b)
        else:
            total += heappushpop(heap, -b)
        if len(heap) == K:
            best = min(best, a * total)
    print(best)
