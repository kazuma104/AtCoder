from collections import deque

N = int(input())
S = input()
line = deque()
flipped = False
for k in range(N):
    if flipped:
        line.appendleft(k + 1)
    else:
        line.append(k + 1)
    if S[k] == "o":
        flipped = not flipped
if flipped:
    line.reverse()
print(*line)
