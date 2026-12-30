import sys
input = sys.stdin.readline

N = int(input())
points = [tuple(map(int, input().split())) for _ in range(N)]
S = input().strip()
right = {}  # 右向きの人の x の最小
left = {}  # 左向きの人の x の最大
for (x, y), c in zip(points, S):
    if c == "R":
        right[y] = min(right.get(y, x), x)
    else:
        left[y] = max(left.get(y, x), x)
print("Yes" if any(y in left and x < left[y] for y, x in right.items()) else "No")
