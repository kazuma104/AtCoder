import sys
from collections import deque
input = sys.stdin.readline

s = deque(input().strip())
reverse = False
for _ in range(int(input())):
    query = input().split()
    if query[0] == "1":
        reverse = not reverse
    else:
        to_front = query[1] == "1"
        if to_front != reverse:
            s.appendleft(query[2])
        else:
            s.append(query[2])
if reverse:
    s.reverse()
print("".join(s))
