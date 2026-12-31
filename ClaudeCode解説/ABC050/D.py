from functools import lru_cache


@lru_cache(maxsize=None)
def f(n):
    # 各桁に 0, 1, 2 を選んで、値が n 以下になる選び方の数
    if n < 0:
        return 0
    if n == 0:
        return 1
    if n == 1:
        return 2
    return f(n // 2) + f((n - 1) // 2) + f((n - 2) // 2)


print(f(int(input())) % (10**9 + 7))
