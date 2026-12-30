from functools import lru_cache


@lru_cache(maxsize=None)
def f(k):
    if k == 0:
        return 1
    return f(k // 2) + f(k // 3)


print(f(int(input())))
