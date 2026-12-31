import sys
from bisect import bisect_left
input = sys.stdin.readline

N = int(input())
A = [0] + list(map(int, input().split()))
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

last = []
ans = [0] * (N + 1)
stack = [(1, 0, -1, 0)]  # (頂点, 親, 戻す場所, 戻す値)
while stack:
    v, parent, place, value = stack.pop()
    if place >= 0:  # 戻るとき
        if value == 0:
            last.pop()
        else:
            last[place] = value
        continue
    i = bisect_left(last, A[v])
    if i == len(last):
        last.append(A[v])
        stack.append((v, parent, i, 0))  # 0 は「増やした」印
    else:
        stack.append((v, parent, i, last[i]))
        last[i] = A[v]
    ans[v] = len(last)
    for u in graph[v]:
        if u != parent:
            stack.append((u, v, -1, 0))
print("\n".join(map(str, ans[1:])))
