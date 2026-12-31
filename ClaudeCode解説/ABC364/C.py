N, X, Y = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))


def solve(values, limit):
    total = 0
    for i, v in enumerate(sorted(values, reverse=True), 1):
        total += v
        if total > limit:
            return i
    return N


print(min(solve(A, X), solve(B, Y)))
