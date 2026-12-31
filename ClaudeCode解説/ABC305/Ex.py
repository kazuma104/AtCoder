import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    X = data[1]
    limit = X
    problems = []
    base = 0
    for a, b in zip(data[2::2], data[3::2]):
        if a == 1:
            base += b
        else:
            problems.append((a, b))
    limit -= base
    N = len(problems)
    if N == 0:
        print(1, base)
        return
    A = [a for a, b in problems]
    B = [b for a, b in problems]
    # costs[r] = [区間 [r-1, r), [r-2, r), ... の費用]
    costs = [[] for _ in range(N + 1)]
    for r in range(1, N + 1):
        order_a, order_b = [], []  # B / (A - 1) の小さい順
        row = costs[r]
        l = r - 1
        while l >= 0:
            a, b = A[l], B[l]
            i = 0
            x = 0
            m = len(order_a)
            while i < m and order_b[i] * (a - 1) < b * (order_a[i] - 1):
                x = x * order_a[i] + order_b[i]
                i += 1
            order_a.insert(i, a)
            order_b.insert(i, b)
            while i <= m:
                x = x * order_a[i] + order_b[i]
                i += 1
            if x > limit:
                break
            row.append(x)
            l -= 1

    SHIFT = 1 << 18  # (合計) * SHIFT + (日数) を 1 つの数で表す

    def solve(penalty):
        dp = [0] * (N + 1)
        extra = penalty * SHIFT + 1
        for r in range(1, N + 1):
            best = 1 << 62
            l = r - 1
            for c in costs[r]:
                t = dp[l] + c * SHIFT
                if t < best:
                    best = t
                l -= 1
            dp[r] = best + extra
        days = dp[N] % SHIFT
        return days, dp[N] // SHIFT - penalty * days

    low, high = 0, limit + 2
    best = solve(0)
    while high - low > 1:
        mid = (low + high) // 2
        result = solve(mid)
        if result[1] <= limit:
            low = mid
            best = result
        else:
            high = mid
    days, total = best
    k = (limit - total) // (low + 1) if low <= limit else 0
    k = min(k, days - 1)
    print(days - k, total + k * (low + 1) + base)


main()
