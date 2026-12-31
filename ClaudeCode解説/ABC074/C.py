A, B, C, D, E, F = map(int, input().split())


def amounts(p, q, limit):
    # p と q を何回か足して作れる、limit 以下の量
    result = set()
    for x in range(0, limit + 1, p):
        for y in range(x, limit + 1, q):
            result.add(y)
    return result


waters = amounts(100 * A, 100 * B, F)
sugars = amounts(C, D, F)

best_total, best_sugar = 100 * A, 0
for water in waters:
    if water == 0:
        continue
    limit = min(F - water, water // 100 * E)  # 入れられる砂糖の上限
    for sugar in sugars:
        if sugar <= limit:
            total = water + sugar
            if sugar * best_total > best_sugar * total:
                best_total, best_sugar = total, sugar
print(best_total, best_sugar)
