h1, h2, h3, w1, w2, w3 = map(int, open(0).read().split())
ans = 0
for a in range(1, h1 - 1):
    for b in range(1, h1 - a):
        c = h1 - a - b  # 1 行目の 3 つ目
        for d in range(1, h2 - 1):
            for e in range(1, h2 - d):
                f = h2 - d - e
                g, h, i = w1 - a - d, w2 - b - e, w3 - c - f  # 3 行目
                if g > 0 and h > 0 and i > 0 and g + h + i == h3:
                    ans += 1
print(ans)
