import sys
from fractions import Fraction
import numpy as np


def solve(A, B):  # Σ |A_i + v B_i| の最小（-1 <= v <= 1）
    sign = np.sign(B)
    use = sign != 0
    a, b = (-A * sign)[use], (B * sign)[use]  # 折れる点は a / b（b > 0）
    x, y = 0, 1
    if len(b):
        order = np.argsort(a / b)
        weight = np.cumsum(b[order])
        i = order[np.searchsorted(2 * weight, weight[-1])]  # 重みの中央値
        x, y = int(a[i]), int(b[i])
    if x > y:
        x, y = 1, 1
    elif x < -y:
        x, y = -1, 1
    return Fraction(int(np.abs(A * y + x * B).sum()), y)


data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N = int(data[0])
A, B = data[1:N + 1], data[N + 1:]
ans = min(solve(A, B), solve(B, A))
print(ans.numerator, ans.denominator)
