def main():
    N = int(input())
    A = [0] + list(map(int, input().split()))
    p = [0] * (N + 1)
    q = [0] * (N + 1)
    low, high = 0, 1 << 100
    for i in range(N, 0, -1):
        a = 1 - sum(p[2 * i::i])
        b = -A[i] - sum(q[2 * i::i])
        p[i], q[i] = a, b
        if a > 0:
            low = max(low, -(b // a))
        elif a < 0:
            high = min(high, b // -a)
        elif b < 0:
            print(-1)
            return
    print(low - A[1] if low <= high else -1)


main()
