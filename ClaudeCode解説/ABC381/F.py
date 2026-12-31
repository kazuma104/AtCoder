import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, A = data[0], data[1:]
    K = 20
    END = N + 1  # 作れない印
    # after[c * (N + 2) + i] = i 番目より後ろで、c が 2 回目に出る場所
    w = N + 2
    after = [END] * (K * w)
    first = [END] * K
    second = [END] * K
    for i in range(N - 1, -1, -1):  # i 番目（1 から）より後ろ = 0 から数えて i 以後
        a = A[i] - 1
        second[a] = first[a]
        first[a] = i + 1
        for c in range(K):
            after[c * w + i] = second[c]
    dp = [END] * (1 << K)
    dp[0] = 0
    best = 0
    for S in range(1 << K):
        p = dp[S]
        if p == END:
            continue
        n = 0
        base = p
        bit = 1
        for c in range(K):
            if S & bit:
                n += 1
            else:
                q = after[base]
                if q < dp[S | bit]:
                    dp[S | bit] = q
            base += w
            bit += bit
        if n > best:
            best = n
    print(2 * best)


main()
