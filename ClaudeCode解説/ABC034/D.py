N, K = map(int, input().split())
bottles = [tuple(map(int, input().split())) for _ in range(N)]


def possible(X):
    scores = sorted((w * (p - X) for w, p in bottles), reverse=True)
    return sum(scores[:K]) >= 0


low, high = 0, 100
for _ in range(60):
    mid = (low + high) / 2
    if possible(mid):
        low = mid
    else:
        high = mid
print(round(low, 9))
