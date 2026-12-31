def good(n):
    return n % sum(map(int, str(n))) == 0


def solve(N):
    if len(N) <= 6:
        n = int(N)
        for a in range(n, 2 * n):
            if good(a) and good(a + 1):
                return a
        return -1
    p = int(N[:3])
    for s in range(p + 1, 1000):
        if sum(map(int, str(s))) == 8:
            return str(s) + "0" * (len(N) - 3)
    return "107" + "0" * (len(N) - 2)


print(solve(input()))
