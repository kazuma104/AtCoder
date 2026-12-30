from collections import deque

K = int(input())
dist = [-1] * K
queue = deque([(1 % K, 1)])  # (余り, 桁の和)
while queue:
    x, d = queue.popleft()
    if dist[x] != -1:
        continue
    dist[x] = d
    queue.appendleft((x * 10 % K, d))  # 費用 0 は先頭へ
    queue.append(((x + 1) % K, d + 1))  # 費用 1 は末尾へ
print(dist[0])
