import sys
from collections import deque
input = sys.stdin.readline

queue = deque()
for _ in range(int(input())):
    q = list(map(int, input().split()))
    if q[0] == 1:
        queue.append([q[2], q[1]])
    else:
        k = q[1]
        total = 0
        while k > 0:
            first = queue[0]
            m = min(k, first[1])
            total += first[0] * m
            k -= m
            first[1] -= m
            if first[1] == 0:
                queue.popleft()
        print(total)
