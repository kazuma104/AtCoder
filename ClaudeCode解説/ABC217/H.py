import sys
from heapq import heappush, heappushpop
input = sys.stdin.readline

N = int(input())
L = [0] * (N + 1)  # 左側の折れる点（符号を逆にして入れる）
R = [0] * (N + 1)  # 右側の折れる点
best = 0
time = 0  # 左は -time、右は +time だけ、ずれている
for _ in range(N):
    t, d, x = map(int, input().split())
    time = t
    if d == 0:  # x より左にいるとダメージ
        r = heappushpop(R, x - time) + time  # 右側と x の中の最小
        best += x - r
        heappush(L, -(r + time))
    else:
        l = -heappushpop(L, -(x + time)) - time  # 左側と x の中の最大
        best += l - x
        heappush(R, l - time)
print(best)
