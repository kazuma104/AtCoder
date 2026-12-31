N, K = map(int, input().split())


def choose2(n):
    return n * (n - 1) // 2 if n >= 2 else 0


def find():
    k = K
    for s in range(3, 3 * N + 1):
        ways = choose2(s - 1) - 3 * choose2(s - N - 1) + 3 * choose2(s - 2 * N - 1)
        if k > ways:
            k -= ways
            continue
        for i in range(1, N + 1):
            t = s - i  # j + k の合計
            low, high = max(1, t - N), min(N, t - 1)
            if low > high:
                continue
            if k > high - low + 1:
                k -= high - low + 1
                continue
            j = low + k - 1
            return i, j, t - j


print(*find())
