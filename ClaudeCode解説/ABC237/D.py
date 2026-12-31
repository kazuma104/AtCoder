from collections import deque

N = int(input())
S = input()
line = deque([N])
for i in range(N, 0, -1):
    if S[i - 1] == "L":
        line.append(i - 1)
    else:
        line.appendleft(i - 1)
print(*line)
