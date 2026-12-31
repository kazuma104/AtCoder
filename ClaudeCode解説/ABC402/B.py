from collections import deque

q = deque()
for _ in range(int(input())):
    s = input().split()
    if s[0] == "1":
        q.append(s[1])
    else:
        print(q.popleft())
