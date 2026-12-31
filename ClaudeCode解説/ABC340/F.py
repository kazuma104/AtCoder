def extended_gcd(a, b):  # a x + b y = g となる (g, x, y)
    if b == 0:
        return a, 1, 0
    g, x, y = extended_gcd(b, a % b)
    return g, y, x - a // b * y


X, Y = map(int, input().split())
g, s, t = extended_gcd(abs(X), abs(Y))
if X < 0:
    s = -s
if Y < 0:
    t = -t
if g > 2:
    print(-1)
else:
    k = 2 // g
    print(-t * k, s * k)
