from collections import deque

N, K = map(int, input().split())
pos = [0] * N
for i, p in enumerate(map(int, input().split())):
    pos[p - 1] = i
small = deque()  # 場所が小さい順の候補（値の番号）
large = deque()
best = N
for v in range(N):
    while small and pos[small[-1]] > pos[v]:
        small.pop()
    small.append(v)
    while large and pos[large[-1]] < pos[v]:
        large.pop()
    large.append(v)
    if small[0] <= v - K:
        small.popleft()
    if large[0] <= v - K:
        large.popleft()
    if v >= K - 1:
        best = min(best, pos[large[0]] - pos[small[0]])
print(best)
