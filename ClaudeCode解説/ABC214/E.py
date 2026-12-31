import sys
from heapq import heappush, heappop
input = sys.stdin.readline

for _ in range(int(input())):
    N = int(input())
    balls = sorted(tuple(map(int, input().split())) for _ in range(N))
    heap = []  # 今入れられるボールの R
    x = 0  # 箱の番号
    i = 0
    answer = "Yes"
    while i < N or heap:
        if not heap:
            x = max(x, balls[i][0])  # 次のボールまで飛ばす
        while i < N and balls[i][0] <= x:
            heappush(heap, balls[i][1])
            i += 1
        if heappop(heap) < x:
            answer = "No"
            break
        x += 1
    print(answer)
