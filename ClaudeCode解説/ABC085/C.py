N, Y = map(int, input().split())


def solve():
    for x in range(N + 1):
        for y in range(N - x + 1):
            z = N - x - y  # 残りは全部、千円札
            if 10000 * x + 5000 * y + 1000 * z == Y:
                return x, y, z
    return -1, -1, -1


print(*solve())
