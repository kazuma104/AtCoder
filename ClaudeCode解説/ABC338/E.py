import sys
input = sys.stdin.readline

N = int(input())
chord = [0] * (2 * N)
for i in range(N):
    a, b = map(int, input().split())
    chord[a - 1] = chord[b - 1] = i
stack = []
opened = [False] * N
crossed = False
for i in chord:
    if not opened[i]:
        opened[i] = True
        stack.append(i)
    elif stack[-1] == i:
        stack.pop()
    else:
        crossed = True
        break
print("Yes" if crossed else "No")
