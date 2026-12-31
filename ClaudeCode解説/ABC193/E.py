from math import gcd

for _ in range(int(input())):
    X, Y, P, Q = map(int, input().split())
    m1 = 2 * (X + Y)
    m2 = P + Q
    g = gcd(m1, m2)
    m = m2 // g
    inverse = pow(m1 // g, -1, m)
    best = float("inf")
    for a in range(X, X + Y):
        for b in range(P, P + Q):
            if (b - a) % g == 0:
                k = (b - a) // g * inverse % m
                best = min(best, a + m1 * k)
    print("infinity" if best == float("inf") else best)
