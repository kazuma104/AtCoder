import sys
from collections import deque
from heapq import heappush, heappop
input = sys.stdin.readline

front = []  # 並べ替えた部分
back = deque()  # まだの部分
for _ in range(int(input())):
    query = input().split()
    if query[0] == "1":
        back.append(int(query[1]))
    elif query[0] == "2":
        print(heappop(front) if front else back.popleft())
    else:
        while back:
            heappush(front, back.pop())
