from itertools import combinations

N, M = map(int, input().split())
shops = [int(input().replace("o", "1").replace("x", "0"), 2) for _ in range(N)]


def solve():
    for k in range(1, N + 1):
        for c in combinations(shops, k):
            taste = 0
            for s in c:
                taste |= s
            if taste == (1 << M) - 1:
                return k


print(solve())
