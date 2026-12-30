A, B = map(int, input().split())


def time(g):
    return B * (g - 1) + A / g**0.5


bottom = int((A / (2 * B)) ** (2 / 3))
ans = min(time(g) for g in range(max(1, bottom - 5), bottom + 6))
print(f"{ans:.10f}")
