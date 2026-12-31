from math import sqrt

A, B = sorted(map(int, input().split()))
flat = 2 * A / sqrt(3)  # 底辺を横に置いたとき
if flat <= B:
    print(f"{flat:.15f}")
else:
    print(f"{sqrt(B * B + (2 * A - sqrt(3) * B) ** 2):.15f}")
