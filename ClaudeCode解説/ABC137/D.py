import sys
from heapq import heappush, heappop
input = sys.stdin.readline

N, M = map(int, input().split())
jobs = [[] for _ in range(M + 1)]  # jobs[a] = a 日後にもらえる報酬
for _ in range(N):
    A, B = map(int, input().split())
    if A <= M:
        jobs[A].append(B)

heap = []
total = 0
for days in range(1, M + 1):  # 残り日数
    for b in jobs[days]:
        heappush(heap, -b)  # 大きい順に取り出すため、符号を変える
    if heap:
        total -= heappop(heap)
print(total)
