import sys
from heapq import heappush, heappushpop
input = sys.stdin.readline

left, right = [], []  # left は符号を変えて入れる
sum_left = sum_right = 0
sum_b = 0

for _ in range(int(input())):
    query = list(map(int, input().split()))
    if query[0] == 1:
        a, b = query[1], query[2]
        sum_b += b
        if len(left) == len(right):  # left を1個増やす
            x = heappushpop(right, a)
            sum_right += a - x
            heappush(left, -x)
            sum_left += x
        else:  # right を1個増やす
            x = -heappushpop(left, -a)
            sum_left += a - x
            heappush(right, x)
            sum_right += x
    else:
        m = -left[0]  # 中央値
        cost = (m * len(left) - sum_left) + (sum_right - m * len(right))
        print(m, cost + sum_b)
