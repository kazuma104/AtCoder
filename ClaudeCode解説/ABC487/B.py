A, B = map(int, input().split())
if B >= 2 * A:
    print(-1)
else:
    total = 0
    x = A
    n = 0
    while total < B:
        total += x
        x /= 2
        n += 1
    print(n)
