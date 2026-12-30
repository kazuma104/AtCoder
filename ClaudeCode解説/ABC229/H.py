from fractions import Fraction
from functools import lru_cache
from math import floor, ceil


def simplest(left, right):
    # left < x < right となる、一番簡単な数
    if (left is None or left < 0) and (right is None or right > 0):
        return Fraction(0)
    if right is None or (left is not None and left >= 0):
        x = Fraction(floor(left) + 1)  # 正の側
    else:
        x = Fraction(ceil(right) - 1)  # 負の側
    size = 1
    while not ((left is None or left < x) and (right is None or x < right)):
        size *= 2
        x = Fraction(floor(left * size) + 1, size)
    return x


@lru_cache(None)
def value(column):
    # column は上から順に並べた文字列
    left, right = [], []
    for i, c in enumerate(column):
        if c == ".":
            continue
        eaten = value(column[:i] + "." + column[i + 1:])
        moved = None
        if i > 0 and column[i - 1] == ".":
            moved = value(column[:i - 1] + c + "." + column[i + 1:])
        if c == "W":  # 進めるのは先手、食べるのは後手
            right.append(eaten)
            if moved is not None:
                left.append(moved)
        else:
            left.append(eaten)
            if moved is not None:
                right.append(moved)
    return simplest(max(left, default=None), min(right, default=None))


N = int(input())
S = [input() for _ in range(N)]
total = sum(value("".join(column)) for column in zip(*S))
print("Takahashi" if total > 0 else "Snuke")
