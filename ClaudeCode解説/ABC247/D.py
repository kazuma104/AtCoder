import sys
from collections import deque
input = sys.stdin.readline

balls = deque()
for _ in range(int(input())):
    query = list(map(int, input().split()))
    if query[0] == 1:
        balls.append([query[1], query[2]])
    else:
        need = query[1]
        total = 0
        while need > 0:
            x, c = balls[0]
            take = min(c, need)
            total += x * take
            need -= take
            if take == c:
                balls.popleft()
            else:
                balls[0][1] -= take
        print(total)
