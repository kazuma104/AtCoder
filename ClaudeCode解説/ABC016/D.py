Ax, Ay, Bx, By = map(int, input().split())
N = int(input())
points = [tuple(map(int, input().split())) for _ in range(N)]


def side(px, py, qx, qy, rx, ry):
    # 点 R が直線 PQ のどちら側にあるか(正か負で分かる)
    return (qx - px) * (ry - py) - (qy - py) * (rx - px)


count = 0
for i in range(N):
    Cx, Cy = points[i]
    Dx, Dy = points[(i + 1) % N]  # 最後の頂点は最初の頂点につながる
    s1 = side(Ax, Ay, Bx, By, Cx, Cy)
    s2 = side(Ax, Ay, Bx, By, Dx, Dy)
    s3 = side(Cx, Cy, Dx, Dy, Ax, Ay)
    s4 = side(Cx, Cy, Dx, Dy, Bx, By)
    if s1 * s2 < 0 and s3 * s4 < 0:
        count += 1

print(count // 2 + 1)
