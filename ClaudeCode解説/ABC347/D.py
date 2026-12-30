a, b, C = map(int, input().split())
c = bin(C).count("1")
t, odd = divmod(a + b - c, 2)
if t < 0 or odd or a < t or b < t or t > 60 - c:
    print(-1)
else:
    x_only = a - t
    X = Y = 0
    for i in range(60):
        bit = 1 << i
        if C & bit:
            if x_only > 0:
                X |= bit
                x_only -= 1
            else:
                Y |= bit
        elif t > 0:
            X |= bit
            Y |= bit
            t -= 1
    print(X, Y)
