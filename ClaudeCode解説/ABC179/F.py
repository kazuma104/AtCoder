import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
bottom = right = N  # まだ白くなっていない長方形の、下と右の境界
down = [N] * (N + 1)  # 列ごとの、一番近い白い行
side = [N] * (N + 1)  # 行ごとの、一番近い白い列
black = (N - 2)**2
for _ in range(Q):
    kind, x = map(int, input().split())
    if kind == 1:
        while right > x:  # 長方形の右端を縮める
            right -= 1
            down[right] = bottom
        black -= down[x] - 2
    else:
        while bottom > x:
            bottom -= 1
            side[bottom] = right
        black -= side[x] - 2
print(black)
