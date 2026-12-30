def main():
    N, C = map(int, input().split())
    A = list(map(int, input().split()))
    B = list(map(int, input().split()))
    # diff[i * N + p] = |A[i] - B[p]|
    diff = [abs(a - b) for a in A for b in B]
    full = 1 << N
    INF = 1 << 61
    dp = [INF] * full
    dp[0] = 0
    count = bytearray(full)
    for S in range(1, full):
        count[S] = count[S >> 1] + (S & 1)
    for S in range(full - 1):
        base = dp[S] + C
        start = count[S]
        free = full - 1 - S
        while free:  # 使っていない場所 i から始める
            bit = free & -free
            free ^= bit
            T = S
            cost = base
            k = (bit.bit_length() - 1) * N + start
            while bit < full and not S & bit:
                cost += diff[k]
                T |= bit
                if cost < dp[T]:
                    dp[T] = cost
                bit <<= 1
                k += N + 1
    print(dp[full - 1] - C)


main()
