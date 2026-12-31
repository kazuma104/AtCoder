import sys

data = list(map(int, sys.stdin.read().split()))
N, M, D = data[:3]
A = data[3:3 + M]

# 札を置いて、横線のたびに隣同士を交換する
card = list(range(N))
for a in A:
    card[a - 1], card[a] = card[a], card[a - 1]

goal = [0] * N  # goal[i] = i から始めて1個分を通った後の場所
for place in range(N):
    goal[card[place]] = place

ans = [-1] * N
for i in range(N):
    if ans[i] != -1:
        continue
    loop = [i]  # i から始まるループを並べる
    v = goal[i]
    while v != i:
        loop.append(v)
        v = goal[v]
    L = len(loop)
    for p in range(L):
        ans[loop[p]] = loop[(p + D) % L]

for v in ans:
    print(v + 1)
