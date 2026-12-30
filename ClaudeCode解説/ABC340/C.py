from functools import lru_cache


@lru_cache(maxsize=None)
def f(x):
    if x < 2:
        return 0
    return x + f(x // 2) + f((x + 1) // 2)


print(f(int(input())))
