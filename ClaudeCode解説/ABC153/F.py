import sys
from collections import deque
input = sys.stdin.readline

N, D, A = map(int, input().split())
monsters = sorted(tuple(map(int, input().split())) for _ in range(N))

queue = deque()  # (効果の終わる位置, ダメージ)
damage = 0  # 今の位置に効いているダメージ
total = 0
for x, h in monsters:
    while queue and queue[0][0] < x:  # 届かなくなった爆弾
        damage -= queue.popleft()[1]
    if h > damage:
        count = (h - damage + A - 1) // A  # 切り上げ
        total += count
        damage += count * A
        queue.append((x + 2 * D, count * A))
print(total)
