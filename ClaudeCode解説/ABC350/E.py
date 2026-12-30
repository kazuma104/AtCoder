from functools import lru_cache

N, A, X, Y = map(int, input().split())


@lru_cache(maxsize=None)
def f(n):
    if n == 0:
        return 0.0
    a = X + f(n // A)
    b = (6 * Y + sum(f(n // k) for k in range(2, 7))) / 5
    return min(a, b)


print(f"{f(N):.15f}")
