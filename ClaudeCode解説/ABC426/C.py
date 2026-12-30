import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
count = [1] * (N + 1)
now = 1  # now より小さいバージョンは、もう空
for _ in range(Q):
    x, y = map(int, input().split())
    moved = 0
    while now <= x:
        moved += count[now]
        now += 1
    count[y] += moved
    print(moved)
