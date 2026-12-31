D, G = map(int, input().split())
problems = [tuple(map(int, input().split())) for _ in range(D)]

best = float("inf")
for bits in range(1 << D):
    score = 0
    count = 0
    highest = -1  # 全部は解かない配点の中で一番高いもの
    for i, (p, c) in enumerate(problems):
        if bits >> i & 1:
            score += 100 * (i + 1) * p + c
            count += p
        else:
            highest = i
    if score < G and highest >= 0:
        point = 100 * (highest + 1)
        need = (G - score + point - 1) // point  # 切り上げ
        if need < problems[highest][0]:
            count += need
            score += need * point
    if score >= G:
        best = min(best, count)
print(best)
