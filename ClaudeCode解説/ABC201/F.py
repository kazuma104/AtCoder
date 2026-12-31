import sys
input = sys.stdin.readline

N = int(input())
place = [0] * (N + 1)
for i, p in enumerate(map(int, input().split()), 1):
    place[p] = i
SA = [0] * (N + 1)  # A の累積和
left = [0] * (N + 1)  # 1〜i 番を全部動かすコスト
move_right = [0] * (N + 2)
for i in range(1, N + 1):
    a, b, c = map(int, input().split())
    SA[i] = SA[i - 1] + a
    left[i] = left[i - 1] + min(a, b)
    move_right[i] = min(a, c)
right = move_right  # i〜N 番を全部動かすコスト
for i in range(N, 0, -1):
    right[i] += right[i + 1]

# 全員を動かす場合
best = min(left[i] + right[i + 1] for i in range(N + 1))

INF = 10**18
tree = [INF] * (N + 1)  # 最小値の BIT
for i in range(1, N + 1):
    low = INF
    x = place[i]
    while x > 0:
        low = min(low, tree[x])
        x -= x & -x
    cost = min(left[i - 1], low + SA[i - 1])
    best = min(best, cost + right[i + 1])
    value = cost - SA[i]
    x = place[i]
    while x <= N:
        tree[x] = min(tree[x], value)
        x += x & -x
print(best)
