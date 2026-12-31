from collections import deque

n = int(input())
a = input().split()

b = deque()
for i, x in enumerate(a):
    if i % 2 == 0:
        b.append(x)
    else:
        b.appendleft(x)
if n % 2 == 1:
    b.reverse()
print(*b)
