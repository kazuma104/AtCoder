def dist(a, b, c, x):
    q, r = divmod(x, a + c)
    return (q * a + min(a, r)) * b

A, B, C, D, E, F, X = map(int, input().split())
t = dist(A, B, C, X)
a = dist(D, E, F, X)
if t > a:
    print("Takahashi")
elif t < a:
    print("Aoki")
else:
    print("Draw")
