from itertools import combinations, combinations_with_replacement
from math import factorial

A = list(map(int, input().split()))
rolls = []  # rolls[n] = n 個を振った結果（面の集まり、確率、キープの選び方）
for n in range(6):
    row = []
    for R in combinations_with_replacement(range(6), n):
        ways = factorial(n)
        for x in range(6):
            ways //= factorial(R.count(x))
        keep = {r for k in range(n + 1) for r in combinations(R, k)}
        row.append((R, ways / 6**n, keep))
    rolls.append(row)


def score(dice):
    points = {}
    for x in dice:
        points[A[x]] = points.get(A[x], 0) + A[x]
    return max(points.values())


last = {}
for n in range(6):
    for K in combinations_with_replacement(range(6), n):
        last[K] = sum(p * score(K + R) for R, p, _ in rolls[5 - n])


def before(table, n_max):  # もう1回前の表を作る
    new = {}
    for n in range(n_max + 1):
        for K in combinations_with_replacement(range(6), n):
            new[K] = sum(
                p * max(table[tuple(sorted(K + r))] for r in keep)
                for _, p, keep in rolls[5 - n]
            )
    return new


middle = before(last, 5)
print(before(middle, 0)[()])
