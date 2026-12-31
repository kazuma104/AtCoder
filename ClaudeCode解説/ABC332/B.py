K, G, M = map(int, input().split())
g = m = 0
for _ in range(K):
    if g == G:
        g = 0
    elif m == 0:
        m = M
    else:
        t = min(m, G - g)
        g += t
        m -= t
print(g, m)
