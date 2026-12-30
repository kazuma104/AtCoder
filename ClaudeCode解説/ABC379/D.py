import sys
from collections import deque
input = sys.stdin.readline

now = 0
planted = deque()  # 植えた時刻（早い順）
for _ in range(int(input())):
    q = list(map(int, input().split()))
    if q[0] == 1:
        planted.append(now)
    elif q[0] == 2:
        now += q[1]
    else:
        count = 0
        while planted and now - planted[0] >= q[1]:
            planted.popleft()
            count += 1
        print(count)
