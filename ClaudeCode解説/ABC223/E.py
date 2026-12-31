def ok(x, y, areas):
    # x × y の範囲に、全部の長方形を置けるか
    if x <= 0 or y <= 0:
        return False
    if len(areas) == 1:
        return x * y >= areas[0]
    for i in range(len(areas)):
        rest = areas[:i] + areas[i + 1:]
        a = areas[i]
        # 幅いっぱいに置く、または高さいっぱいに置く
        if ok(x, y - (a + x - 1) // x, rest) or ok(x - (a + y - 1) // y, y, rest):
            return True
    return False


X, Y, A, B, C = map(int, input().split())
print("Yes" if ok(X, Y, [A, B, C]) else "No")
