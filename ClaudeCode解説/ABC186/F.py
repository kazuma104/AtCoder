import sys
input = sys.stdin.readline

H, W, M = map(int, input().split())
row_wall = [W + 1] * (H + 1)  # 行ごとの、最初の障害物の列
col_wall = [H + 1] * (W + 1)  # 列ごとの、最初の障害物の行
for _ in range(M):
    x, y = map(int, input().split())
    row_wall[x] = min(row_wall[x], y)
    col_wall[y] = min(col_wall[y], x)

right = row_wall[1] - 1  # 1行目で進める列の数
vanish = [[] for _ in range(H + 2)]
for y in range(1, right + 1):
    vanish[col_wall[y]].append(y)

tree = [0] + [i & -i for i in range(1, W + 1)]  # 全部 1 の BIT
marks = right  # 1〜right 列の印の数

ans = 0
for x in range(1, H + 1):
    for y in vanish[x]:  # 障害物に当たった列の印を消す
        marks -= 1
        while y <= W:
            tree[y] -= 1
            y += y & -y
    if x < col_wall[1]:
        free = row_wall[x] - 1
        ans += free
        if free < right:
            left = 0  # 1〜free 列の印の数
            i = free
            while i > 0:
                left += tree[i]
                i -= i & -i
            ans += marks - left
    else:
        ans += marks
print(ans)
