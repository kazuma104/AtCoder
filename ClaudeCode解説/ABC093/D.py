from math import isqrt

Q = int(input())
for _ in range(Q):
    A, B = sorted(map(int, input().split()))
    if B - A <= 1:
        print(2 * A - 2)
    else:
        C = isqrt(A * B - 1)  # C × C < A × B となる最大の整数
        if C * (C + 1) >= A * B:
            print(2 * C - 2)
        else:
            print(2 * C - 1)
