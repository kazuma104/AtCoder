import sys
input = sys.stdin.readline

N, D = map(int, input().split())
walls = []
for _ in range(N):
    l, r = map(int, input().split())
    walls.append((r, l))
walls.sort()

count = 0
reach = 0  # 最後のパンチが届いた列
for r, l in walls:
    if l > reach:
        count += 1
        reach = r + D - 1
print(count)
