from functools import lru_cache

X, Y = map(int, input().split())


@lru_cache(None)
def f(y):
    if y <= X:
        return X - y
    best = y - X
    if y % 2 == 0:
        best = min(best, 1 + f(y // 2))
    else:
        best = min(best, 2 + f((y - 1) // 2), 2 + f((y + 1) // 2))
    return best


print(f(Y))
