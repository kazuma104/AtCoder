K = int(input())
X, Y = map(int, input().split())


def step(x, y):
    # 残りの差 (x, y) に対する、次の1打の動き
    if x < 0:
        a, b = step(-x, y)
        return -a, b
    if y < 0:
        a, b = step(x, -y)
        return a, -b
    if x < y:
        a, b = step(y, x)
        return b, a
    # ここでは x >= y >= 0
    d = x + y
    if d == K:
        return x, y
    if d < 2 * K and d % 2 == 0:
        return d // 2, -(K - d // 2)
    return K, 0


if K % 2 == 0 and (X + Y) % 2 == 1:
    print(-1)
else:
    route = []
    x = y = 0
    while (x, y) != (X, Y):
        a, b = step(X - x, Y - y)
        x += a
        y += b
        route.append((x, y))
    print(len(route))
    for point in route:
        print(*point)
