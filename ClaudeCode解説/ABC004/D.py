R, G, B = map(int, input().split())


def cost(center, start, n):
    # center にある n 個を、start から始まる連続した箱へ1個ずつ運ぶ回数
    return sum(abs(center - x) for x in range(start, start + n))


ans = float("inf")
for left in range(-700, 701):  # 緑の左端
    # 赤：右端が left - 1 以下になるように
    red = min(-100 - R // 2, left - R)
    # 青：左端が left + G 以上になるように
    blue = max(100 - B // 2, left + G)
    total = cost(-100, red, R) + cost(0, left, G) + cost(100, blue, B)
    ans = min(ans, total)
print(ans)
