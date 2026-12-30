from functools import lru_cache

N, X = map(int, input().split())
A = list(map(int, input().split()))


@lru_cache(None)
def f(i, x):
    # 硬貨 i 以上だけを使って x 円にする、最小の枚数（x は A[i] の倍数）
    if i == N - 1:
        return x // A[i]
    r = x % A[i + 1]
    best = r // A[i] + f(i + 1, x - r)
    if r > 0:
        up = A[i + 1] - r
        best = min(best, up // A[i] + f(i + 1, x + up))
    return best


print(f(0, X))
